"""
Database module for managing the game leaderboard using SQLite.
"""
import sqlite3
import os
from datetime import datetime


class LeaderboardDB:
    """Handles all database operations for the leaderboard."""
    
    def __init__(self, db_name="leaderboard.db"):
        """Initialize the database connection and create tables if needed."""
        self.db_name = db_name
        self.init_database()
    
    def init_database(self):
        """Create the leaderboard table if it doesn't exist."""
        conn = sqlite3.connect(self.db_name)
        cursor = conn.cursor()
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS leaderboard (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                player_name TEXT NOT NULL,
                score INTEGER NOT NULL,
                game_time REAL NOT NULL,
                date_played TEXT NOT NULL
            )
        ''')
        conn.commit()
        conn.close()
    
    def add_score(self, player_name, score, game_time):
        """Add a new score to the leaderboard.
        
        Args:
            player_name: Name of the player
            score: Final score achieved
            game_time: Time survived in seconds
        """
        conn = sqlite3.connect(self.db_name)
        cursor = conn.cursor()
        date_played = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        cursor.execute('''
            INSERT INTO leaderboard (player_name, score, game_time, date_played)
            VALUES (?, ?, ?, ?)
        ''', (player_name, score, game_time, date_played))
        conn.commit()
        conn.close()
    
    def get_top_scores(self, limit=10):
        """Get the top scores from the leaderboard.
        
        Args:
            limit: Maximum number of scores to return
            
        Returns:
            List of tuples (player_name, score, game_time, date_played)
        """
        conn = sqlite3.connect(self.db_name)
        cursor = conn.cursor()
        cursor.execute('''
            SELECT player_name, score, game_time, date_played
            FROM leaderboard
            ORDER BY score DESC, game_time DESC
            LIMIT ?
        ''', (limit,))
        scores = cursor.fetchall()
        conn.close()
        return scores
    
    def clear_leaderboard(self):
        """Clear all entries from the leaderboard."""
        conn = sqlite3.connect(self.db_name)
        cursor = conn.cursor()
        cursor.execute('DELETE FROM leaderboard')
        conn.commit()
        conn.close()
