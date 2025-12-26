"""
Advanced Snake Game with Pygame
Features: Sound effects, animations, score system, timer, and leaderboard
"""
import pygame
import random
import sys
import math
from database import LeaderboardDB

# Initialize Pygame and mixer for sound
pygame.init()
pygame.mixer.init()

# Game Constants
WINDOW_WIDTH = 800
WINDOW_HEIGHT = 600
GRID_SIZE = 20
GRID_WIDTH = WINDOW_WIDTH // GRID_SIZE
GRID_HEIGHT = WINDOW_HEIGHT // GRID_SIZE
FPS = 10

# Colors
BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
RED = (255, 0, 0)
GREEN = (0, 255, 0)
BLUE = (0, 0, 255)
YELLOW = (255, 255, 0)
ORANGE = (255, 165, 0)
PURPLE = (128, 0, 128)
DARK_GREEN = (0, 150, 0)
LIGHT_GREEN = (144, 238, 144)
GRAY = (128, 128, 128)
LIGHT_GRAY = (200, 200, 200)


class Particle:
    """Simple particle for visual effects."""
    
    def __init__(self, x, y, color):
        self.x = x
        self.y = y
        self.vx = random.uniform(-3, 3)
        self.vy = random.uniform(-3, 3)
        self.life = 30
        self.color = color
        self.size = random.randint(3, 8)
    
    def update(self):
        self.x += self.vx
        self.y += self.vy
        self.life -= 1
        self.size = max(1, self.size - 0.2)
    
    def is_alive(self):
        return self.life > 0
    
    def draw(self, surface):
        if self.is_alive():
            # Fade effect through size reduction rather than alpha
            pygame.draw.circle(surface, self.color, (int(self.x), int(self.y)), int(self.size))


class Food:
    """Food item with animation."""
    
    def __init__(self):
        self.position = [random.randint(0, GRID_WIDTH - 1), random.randint(0, GRID_HEIGHT - 1)]
        self.color = RED
        self.pulse = 0
        self.pulse_direction = 1
    
    def update(self):
        """Animate the food with pulsing effect."""
        self.pulse += 0.1 * self.pulse_direction
        if self.pulse >= 1 or self.pulse <= 0:
            self.pulse_direction *= -1
    
    def draw(self, surface):
        """Draw the food with pulsing animation."""
        size = GRID_SIZE - 4 + int(self.pulse * 4)
        x = self.position[0] * GRID_SIZE + GRID_SIZE // 2
        y = self.position[1] * GRID_SIZE + GRID_SIZE // 2
        pygame.draw.circle(surface, self.color, (x, y), size // 2)
        # Draw a shine effect
        shine_offset = size // 4
        pygame.draw.circle(surface, ORANGE, (x - shine_offset, y - shine_offset), size // 6)
    
    def randomize_position(self, snake_body):
        """Place food at a random position not occupied by snake."""
        while True:
            self.position = [random.randint(0, GRID_WIDTH - 1), random.randint(0, GRID_HEIGHT - 1)]
            if self.position not in snake_body:
                break


class Snake:
    """Snake with smooth animations."""
    
    def __init__(self):
        self.body = [[GRID_WIDTH // 2, GRID_HEIGHT // 2]]
        self.direction = [1, 0]
        self.grow = False
        self.color = GREEN
        self.head_color = DARK_GREEN
    
    def move(self):
        """Move the snake in the current direction."""
        new_head = [self.body[0][0] + self.direction[0], self.body[0][1] + self.direction[1]]
        self.body.insert(0, new_head)
        if not self.grow:
            self.body.pop()
        else:
            self.grow = False
    
    def change_direction(self, new_direction):
        """Change snake direction if valid."""
        # Prevent moving in opposite direction
        if [new_direction[0] * -1, new_direction[1] * -1] != self.direction:
            self.direction = new_direction
    
    def check_collision(self):
        """Check if snake collided with walls or itself."""
        head = self.body[0]
        # Wall collision
        if head[0] < 0 or head[0] >= GRID_WIDTH or head[1] < 0 or head[1] >= GRID_HEIGHT:
            return True
        # Self collision
        if head in self.body[1:]:
            return True
        return False
    
    def eat_food(self, food):
        """Check if snake ate the food."""
        if self.body[0] == food.position:
            self.grow = True
            return True
        return False
    
    def draw(self, surface):
        """Draw the snake with gradient effect."""
        for i, segment in enumerate(self.body):
            x = segment[0] * GRID_SIZE
            y = segment[1] * GRID_SIZE
            
            # Gradient effect from head to tail
            if i == 0:
                # Head - darker and larger
                color = self.head_color
                size = GRID_SIZE - 2
                pygame.draw.rect(surface, color, (x + 1, y + 1, size, size), border_radius=5)
                # Draw eyes
                eye_size = 3
                pygame.draw.circle(surface, WHITE, (x + 8, y + 8), eye_size)
                pygame.draw.circle(surface, WHITE, (x + GRID_SIZE - 8, y + 8), eye_size)
            else:
                # Body segments with gradient
                brightness = 255 - min(i * 10, 150)
                color = (0, brightness, 0)
                size = GRID_SIZE - 4
                pygame.draw.rect(surface, color, (x + 2, y + 2, size, size), border_radius=3)


class SoundManager:
    """Manages all game sounds."""
    
    def __init__(self):
        self.sounds = {}

        pygame.mixer.set_num_channels(16)

        self.music_enabled = True
        self.sfx_enabled = True

        self.eat_sound = pygame.mixer.Sound("sounds/eat_sound.wav")
        self.game_over_sound = pygame.mixer.Sound("sounds/game_over.wav")

        # Optional: set SFX volume
        self.eat_sound.set_volume(0.7)
        self.game_over_sound.set_volume(0.7)

        self.create_sounds()
    
    def create_sounds(self):
        """Initialize sound system. To add audio, place sound files in sounds/ directory."""
        try:
            # Sound system is ready for extension
            # To add sounds: place audio files in sounds/ directory and load them here
            pass
        except Exception as e:
            print(f"Sound initialization warning: {e}")
    
    def play_eat_sound(self):
        """Play sound when snake eats food."""
        if self.sfx_enabled:
            try:
                self.eat_sound.play()
            except Exception as e:
                pass
    
    def play_game_over_sound(self):
        """Play sound when game is over."""
        if self.sfx_enabled:
            try:
                self.game_over_sound.play()
            except Exception as e:
                pass
    
    def play_background_music(self):
        """Play background music (if available)."""
        if self.music_enabled:
            try:
                pygame.mixer.music.load('sounds/background.mp3')
                pygame.mixer.music.set_volume(0.4)
                pygame.mixer.music.play(-1)
            except Exception as e:
                pass
    
    def stop_background_music(self):
        """Stop background music."""
        try:
            pygame.mixer.music.stop()
        except Exception as e:
            pass


class Game:
    """Main game class managing all game logic."""
    
    def __init__(self):
        self.screen = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT))
        pygame.display.set_caption("Advanced Snake Game")
        self.clock = pygame.time.Clock()
        self.font = pygame.font.Font(None, 36)
        self.small_font = pygame.font.Font(None, 24)
        self.large_font = pygame.font.Font(None, 48)
        
        self.db = LeaderboardDB()
        self.sound_manager = SoundManager()
        
        self.reset_game()
        self.state = "MENU"  # MENU, PLAYING, GAME_OVER, LEADERBOARD, NAME_INPUT
        self.particles = []
        self.player_name = ""
        
    def reset_game(self):
        """Reset game state for a new game."""
        self.snake = Snake()
        self.food = Food()
        self.score = 0
        self.game_time = 0
        self.start_ticks = pygame.time.get_ticks()
        self.paused = False
        self.particles = []
    
    def handle_events(self):
        """Handle all pygame events."""
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return False
            
            if event.type == pygame.KEYDOWN:
                if self.state == "MENU":
                    if event.key == pygame.K_SPACE:
                        self.state = "PLAYING"
                        self.reset_game()
                        self.sound_manager.play_background_music()
                    elif event.key == pygame.K_l:
                        self.state = "LEADERBOARD"
                    elif event.key == pygame.K_q:
                        return False
                
                elif self.state == "PLAYING":
                    if event.key == pygame.K_UP:
                        self.snake.change_direction([0, -1])
                    elif event.key == pygame.K_DOWN:
                        self.snake.change_direction([0, 1])
                    elif event.key == pygame.K_LEFT:
                        self.snake.change_direction([-1, 0])
                    elif event.key == pygame.K_RIGHT:
                        self.snake.change_direction([1, 0])
                    elif event.key == pygame.K_p:
                        self.paused = not self.paused
                    elif event.key == pygame.K_ESCAPE:
                        self.state = "MENU"
                
                elif self.state == "GAME_OVER":
                    if event.key == pygame.K_RETURN:
                        if self.score > 0:
                            self.state = "NAME_INPUT"
                            self.player_name = ""
                        else:
                            self.state = "MENU"
                    elif event.key == pygame.K_SPACE:
                        self.state = "PLAYING"
                        self.reset_game()
                    elif event.key == pygame.K_ESCAPE:
                        self.state = "MENU"
                
                elif self.state == "NAME_INPUT":
                    if event.key == pygame.K_RETURN and len(self.player_name) > 0:
                        self.db.add_score(self.player_name, self.score, self.game_time)
                        self.state = "LEADERBOARD"
                    elif event.key == pygame.K_BACKSPACE:
                        self.player_name = self.player_name[:-1]
                    elif event.key == pygame.K_ESCAPE:
                        self.state = "MENU"
                    elif len(self.player_name) < 20 and event.unicode.isprintable():
                        self.player_name += event.unicode
                
                elif self.state == "LEADERBOARD":
                    if event.key == pygame.K_ESCAPE or event.key == pygame.K_SPACE:
                        self.state = "MENU"
        
        return True
    
    def update(self):
        """Update game logic."""
        if self.state == "PLAYING" and not self.paused:
            # Update timer
            self.game_time = (pygame.time.get_ticks() - self.start_ticks) / 1000.0
            
            # Update food animation
            self.food.update()
            
            # Move snake
            self.snake.move()
            
            # Check collision
            if self.snake.check_collision():
                self.state = "GAME_OVER"
                self.sound_manager.play_game_over_sound()
                self.sound_manager.stop_background_music()
                # Create explosion particles
                head = self.snake.body[0]
                for _ in range(30):
                    x = head[0] * GRID_SIZE + GRID_SIZE // 2
                    y = head[1] * GRID_SIZE + GRID_SIZE // 2
                    self.particles.append(Particle(x, y, RED))
            
            # Check if food eaten
            if self.snake.eat_food(self.food):
                self.score += 10
                self.sound_manager.play_eat_sound()
                self.food.randomize_position(self.snake.body)
                # Create particle effect
                head = self.snake.body[0]
                for _ in range(15):
                    x = head[0] * GRID_SIZE + GRID_SIZE // 2
                    y = head[1] * GRID_SIZE + GRID_SIZE // 2
                    self.particles.append(Particle(x, y, YELLOW))
        
        # Update particles
        self.particles = [p for p in self.particles if p.is_alive()]
        for particle in self.particles:
            particle.update()
    
    def draw(self):
        """Draw everything on screen."""
        self.screen.fill(BLACK)
        
        if self.state == "MENU":
            self.draw_menu()
        elif self.state == "PLAYING":
            self.draw_game()
        elif self.state == "GAME_OVER":
            self.draw_game_over()
        elif self.state == "NAME_INPUT":
            self.draw_name_input()
        elif self.state == "LEADERBOARD":
            self.draw_leaderboard()
        
        pygame.display.flip()
    
    def draw_menu(self):
        """Draw the main menu."""
        title = self.large_font.render("SNAKE GAME", True, GREEN)
        title_rect = title.get_rect(center=(WINDOW_WIDTH // 2, 100))
        self.screen.blit(title, title_rect)
        
        # Animated snake decoration
        time = pygame.time.get_ticks() / 1000.0
        for i in range(5):
            x = WINDOW_WIDTH // 2 + math.cos(time + i) * 100
            y = 200 + i * 30
            pygame.draw.circle(self.screen, GREEN, (int(x), int(y)), 15)
        
        instructions = [
            "Press SPACE to Start",
            "Press L for Leaderboard",
            "Press Q to Quit",
            "",
            "Use Arrow Keys to Move",
            "Press P to Pause",
        ]
        
        y_offset = 300
        for instruction in instructions:
            text = self.small_font.render(instruction, True, WHITE)
            text_rect = text.get_rect(center=(WINDOW_WIDTH // 2, y_offset))
            self.screen.blit(text, text_rect)
            y_offset += 35
    
    def draw_game(self):
        """Draw the game screen."""
        # Draw grid
        for x in range(0, WINDOW_WIDTH, GRID_SIZE):
            pygame.draw.line(self.screen, GRAY, (x, 0), (x, WINDOW_HEIGHT), 1)
        for y in range(0, WINDOW_HEIGHT, GRID_SIZE):
            pygame.draw.line(self.screen, GRAY, (0, y), (WINDOW_WIDTH, y), 1)
        
        # Draw game objects
        self.food.draw(self.screen)
        self.snake.draw(self.screen)
        
        # Draw particles
        for particle in self.particles:
            particle.draw(self.screen)
        
        # Draw score
        score_text = self.font.render(f"Score: {self.score}", True, WHITE)
        self.screen.blit(score_text, (10, 10))
        
        # Draw timer
        timer_text = self.font.render(f"Time: {self.game_time:.1f}s", True, WHITE)
        self.screen.blit(timer_text, (WINDOW_WIDTH - 200, 10))
        
        # Draw pause indicator
        if self.paused:
            pause_text = self.large_font.render("PAUSED", True, YELLOW)
            pause_rect = pause_text.get_rect(center=(WINDOW_WIDTH // 2, WINDOW_HEIGHT // 2))
            # Draw semi-transparent background
            overlay = pygame.Surface((WINDOW_WIDTH, WINDOW_HEIGHT))
            overlay.set_alpha(128)
            overlay.fill(BLACK)
            self.screen.blit(overlay, (0, 0))
            self.screen.blit(pause_text, pause_rect)
    
    def draw_game_over(self):
        """Draw the game over screen."""
        # Draw the final game state in background
        self.draw_game()
        
        # Overlay
        overlay = pygame.Surface((WINDOW_WIDTH, WINDOW_HEIGHT))
        overlay.set_alpha(200)
        overlay.fill(BLACK)
        self.screen.blit(overlay, (0, 0))
        
        # Game over text
        game_over_text = self.large_font.render("GAME OVER", True, RED)
        game_over_rect = game_over_text.get_rect(center=(WINDOW_WIDTH // 2, WINDOW_HEIGHT // 2 - 100))
        self.screen.blit(game_over_text, game_over_rect)
        
        # Score
        score_text = self.font.render(f"Final Score: {self.score}", True, WHITE)
        score_rect = score_text.get_rect(center=(WINDOW_WIDTH // 2, WINDOW_HEIGHT // 2 - 30))
        self.screen.blit(score_text, score_rect)
        
        # Time
        time_text = self.font.render(f"Time Survived: {self.game_time:.1f}s", True, WHITE)
        time_rect = time_text.get_rect(center=(WINDOW_WIDTH // 2, WINDOW_HEIGHT // 2 + 10))
        self.screen.blit(time_text, time_rect)
        
        # Instructions
        instructions = [
            "Press ENTER to Save Score",
            "Press SPACE to Play Again",
            "Press ESC for Menu"
        ]
        
        y_offset = WINDOW_HEIGHT // 2 + 80
        for instruction in instructions:
            text = self.small_font.render(instruction, True, LIGHT_GRAY)
            text_rect = text.get_rect(center=(WINDOW_WIDTH // 2, y_offset))
            self.screen.blit(text, text_rect)
            y_offset += 35
    
    def draw_name_input(self):
        """Draw the name input screen."""
        self.screen.fill(BLACK)
        
        title = self.large_font.render("Enter Your Name", True, GREEN)
        title_rect = title.get_rect(center=(WINDOW_WIDTH // 2, 150))
        self.screen.blit(title, title_rect)
        
        # Input box
        box_width = 400
        box_height = 50
        box_x = (WINDOW_WIDTH - box_width) // 2
        box_y = WINDOW_HEIGHT // 2 - 50
        pygame.draw.rect(self.screen, WHITE, (box_x, box_y, box_width, box_height), 2)
        
        # Player name
        name_text = self.font.render(self.player_name, True, WHITE)
        name_rect = name_text.get_rect(center=(WINDOW_WIDTH // 2, WINDOW_HEIGHT // 2 - 25))
        self.screen.blit(name_text, name_rect)
        
        # Cursor blink
        if pygame.time.get_ticks() % 1000 < 500:
            cursor_x = name_rect.right + 5
            cursor_y = box_y + 10
            pygame.draw.line(self.screen, WHITE, (cursor_x, cursor_y), (cursor_x, cursor_y + 30), 2)
        
        # Instructions
        instruction = self.small_font.render("Press ENTER to submit, ESC to cancel", True, LIGHT_GRAY)
        instruction_rect = instruction.get_rect(center=(WINDOW_WIDTH // 2, WINDOW_HEIGHT // 2 + 50))
        self.screen.blit(instruction, instruction_rect)
        
        # Score reminder
        score_text = self.small_font.render(f"Score: {self.score} | Time: {self.game_time:.1f}s", True, YELLOW)
        score_rect = score_text.get_rect(center=(WINDOW_WIDTH // 2, WINDOW_HEIGHT // 2 + 100))
        self.screen.blit(score_text, score_rect)
    
    def draw_leaderboard(self):
        """Draw the leaderboard screen."""
        self.screen.fill(BLACK)
        
        title = self.large_font.render("LEADERBOARD", True, YELLOW)
        title_rect = title.get_rect(center=(WINDOW_WIDTH // 2, 50))
        self.screen.blit(title, title_rect)
        
        # Get top scores
        scores = self.db.get_top_scores(10)
        
        if not scores:
            no_scores = self.font.render("No scores yet!", True, WHITE)
            no_scores_rect = no_scores.get_rect(center=(WINDOW_WIDTH // 2, WINDOW_HEIGHT // 2))
            self.screen.blit(no_scores, no_scores_rect)
        else:
            # Headers
            y_offset = 120
            headers = ["Rank", "Name", "Score", "Time", "Date"]
            x_positions = [100, 200, 400, 500, 600]
            
            for i, header in enumerate(headers):
                header_text = self.small_font.render(header, True, LIGHT_GRAY)
                self.screen.blit(header_text, (x_positions[i], y_offset))
            
            y_offset += 40
            
            # Scores
            for i, (name, score, game_time, date) in enumerate(scores):
                rank = str(i + 1)
                color = YELLOW if i < 3 else WHITE
                
                rank_text = self.small_font.render(rank, True, color)
                name_text = self.small_font.render(name[:15], True, color)
                score_text = self.small_font.render(str(score), True, color)
                time_text = self.small_font.render(f"{game_time:.1f}s", True, color)
                date_text = self.small_font.render(date.split()[0], True, color)
                
                self.screen.blit(rank_text, (x_positions[0], y_offset))
                self.screen.blit(name_text, (x_positions[1], y_offset))
                self.screen.blit(score_text, (x_positions[2], y_offset))
                self.screen.blit(time_text, (x_positions[3], y_offset))
                self.screen.blit(date_text, (x_positions[4], y_offset))
                
                y_offset += 35
        
        # Instructions
        instruction = self.small_font.render("Press ESC or SPACE to return to menu", True, LIGHT_GRAY)
        instruction_rect = instruction.get_rect(center=(WINDOW_WIDTH // 2, WINDOW_HEIGHT - 50))
        self.screen.blit(instruction, instruction_rect)
    
    def run(self):
        """Main game loop."""
        running = True
        while running:
            running = self.handle_events()
            self.update()
            self.draw()
            self.clock.tick(FPS)
        
        pygame.quit()
        sys.exit()


def main():
    """Entry point of the game."""
    game = Game()
    game.run()


if __name__ == "__main__":
    main()
