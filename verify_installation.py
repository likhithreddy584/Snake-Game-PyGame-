#!/usr/bin/env python3
"""
Test script to verify that the game installation is working correctly.
Run this before playing the game to check all dependencies.
"""
import sys
import os

def test_python_version():
    """Check if Python version is adequate."""
    print("Testing Python version...")
    version = sys.version_info
    if version.major >= 3 and version.minor >= 7:
        print(f"  ✓ Python {version.major}.{version.minor}.{version.micro} (OK)")
        return True
    else:
        print(f"  ✗ Python {version.major}.{version.minor}.{version.micro} (Need 3.7+)")
        return False

def test_pygame():
    """Check if pygame is installed and working."""
    print("Testing Pygame installation...")
    try:
        import pygame
        print(f"  ✓ Pygame {pygame.version.ver} (OK)")
        
        # Set dummy drivers for headless testing
        os.environ['SDL_VIDEODRIVER'] = 'dummy'
        os.environ['SDL_AUDIODRIVER'] = 'dummy'
        pygame.init()
        pygame.quit()
        print("  ✓ Pygame initialization (OK)")
        return True
    except ImportError:
        print("  ✗ Pygame not installed")
        print("    Run: pip install -r requirements.txt")
        return False
    except Exception as e:
        print(f"  ✗ Pygame error: {e}")
        return False

def test_database():
    """Check if database module works."""
    print("Testing Database module...")
    try:
        from database import LeaderboardDB
        db = LeaderboardDB('test_verify.db')
        db.add_score('TestUser', 100, 30.0)
        scores = db.get_top_scores(1)
        os.remove('test_verify.db')
        print("  ✓ Database operations (OK)")
        return True
    except Exception as e:
        print(f"  ✗ Database error: {e}")
        return False

def test_game_components():
    """Check if game components load correctly."""
    print("Testing Game components...")
    try:
        # Set dummy drivers for headless testing
        os.environ['SDL_VIDEODRIVER'] = 'dummy'
        os.environ['SDL_AUDIODRIVER'] = 'dummy'
        
        import pygame
        pygame.init()
        
        from snake_game import Snake, Food, Particle, SoundManager
        
        # Quick instantiation test
        snake = Snake()
        food = Food()
        particle = Particle(100, 100, (255, 0, 0))
        sound_mgr = SoundManager()
        
        pygame.quit()
        print("  ✓ Game components load (OK)")
        return True
    except Exception as e:
        print(f"  ✗ Game components error: {e}")
        return False

def main():
    """Run all tests."""
    print("=" * 50)
    print("Snake Game - Installation Verification")
    print("=" * 50)
    print()
    
    tests = [
        test_python_version(),
        test_pygame(),
        test_database(),
        test_game_components()
    ]
    
    print()
    print("=" * 50)
    if all(tests):
        print("✓✓✓ All tests passed! You're ready to play!")
        print("=" * 50)
        print()
        print("Run the game with:")
        print("  python snake_game.py")
        print("or")
        print("  python3 snake_game.py")
        return 0
    else:
        print("✗✗✗ Some tests failed. Please fix the issues above.")
        print("=" * 50)
        return 1

if __name__ == "__main__":
    sys.exit(main())
