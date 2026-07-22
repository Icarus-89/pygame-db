import pygame
import sqlite3
import random
import os

# Setup
pygame.init()
screen = pygame.display.set_mode((800, 600))
clock = pygame.time.Clock()
font = pygame.font.Font(None, 36)

# Database
db_path = os.path.join(os.getcwd(), 'game.db')
conn = sqlite3.connect(db_path)
conn.execute('CREATE TABLE IF NOT EXISTS scores (name TEXT, score INT)')

# Get player name
def get_name():
    name = ""
    while True:
        screen.fill((30, 30, 50))
        # Title
        title = font.render("COIN CHASE GAME", True, (255, 255, 0))
        screen.blit(title, (280, 100))
        
        # Instructions
        instr = font.render("Enter your name and press ENTER:", True, (255, 255, 255))
        screen.blit(instr, (220, 200))
        
        # Name box
        name_box = pygame.Rect(300, 250, 200, 40)
        pygame.draw.rect(screen, (255, 255, 255), name_box, 2)
        name_text = font.render(name if name else "Type here...", True, (255, 255, 255))
        screen.blit(name_text, (310, 260))
        
        pygame.display.flip()
        
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                return None
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_RETURN and name:
                    return name
                elif event.key == pygame.K_BACKSPACE:
                    name = name[:-1]
                elif event.unicode.isalnum() and len(name) < 10:
                    name += event.unicode
        clock.tick(60)

# Show score after game
def show_score(name, score, top_scores):
    while True:
        screen.fill((30, 30, 50))
        
        # Results
        result = font.render(f"{name}'s Score: {score}", True, (0, 255, 0))
        screen.blit(result, (300, 100))
        
        # Leaderboard title
        leader = font.render("TOP SCORES:", True, (255, 200, 0))
        screen.blit(leader, (320, 180))
        
        # Show top scores
        y = 230
        for i, (n, s) in enumerate(top_scores, 1):
            score_text = font.render(f"{i}. {n}: {s}", True, (200, 200, 200))
            screen.blit(score_text, (300, y))
            y += 40
        
        # Options
        play_again = font.render("Press SPACE to play again", True, (255, 255, 0))
        quit_game = font.render("Press Q to quit", True, (255, 150, 150))
        screen.blit(play_again, (270, 450))
        screen.blit(quit_game, (320, 500))
        
        pygame.display.flip()
        
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return False
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_SPACE:
                    return True
                if event.key == pygame.K_q:
                    return False
        clock.tick(60)

# Main game function
def play_game(name):
    # Game variables
    player_x, player_y = 400, 300
    score = 0
    health = 100
    
    # Create objects
    coins = [[random.randint(50, 750), random.randint(50, 550)] for _ in range(10)]
    enemies = [[random.randint(100, 700), random.randint(100, 500), 2] for _ in range(3)]
    
    # Game loop
    running = True
    while running:
        screen.fill((40, 40, 60))
        
        # Check quit
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return False
        
        # Move player
        keys = pygame.key.get_pressed()
        if keys[pygame.K_LEFT] and player_x > 20: player_x -= 15
        if keys[pygame.K_RIGHT] and player_x < 780: player_x += 15
        if keys[pygame.K_UP] and player_y > 20: player_y -= 15
        if keys[pygame.K_DOWN] and player_y < 580: player_y += 15
        
        # Draw player
        pygame.draw.circle(screen, (0, 255, 0), (player_x, player_y), 20)
        
        # Enemies
        for enemy in enemies:
            # Move toward player
            if enemy[0] < player_x: enemy[0] += enemy[2]
            else: enemy[0] -= enemy[2]
            if enemy[1] < player_y: enemy[1] += enemy[2]
            else: enemy[1] -= enemy[2]
            
            # Draw enemy
            pygame.draw.circle(screen, (255, 0, 0), (int(enemy[0]), int(enemy[1])), 25)
            
            # Check collision
            dist = ((player_x - enemy[0])**2 + (player_y - enemy[1])**2)**0.5
            if dist < 45:
                health -= 10
                enemy[0], enemy[1] = random.randint(100, 700), random.randint(100, 500)
        
        # Coins
        for coin in coins[:]:
            pygame.draw.circle(screen, (255, 255, 0), (coin[0], coin[1]), 10)
            
            # Collect coin
            dist = ((player_x - coin[0])**2 + (player_y - coin[1])**2)**0.5
            if dist < 30:
                score += 10
                coins.remove(coin)
                coins.append([random.randint(50, 750), random.randint(50, 550)])
        
        # Draw UI
        # Health bar
        pygame.draw.rect(screen, (255, 0, 0), (10, 40, 200, 20))
        pygame.draw.rect(screen, (0, 255, 0), (10, 40, health*2, 20))
        
        # Texts
        score_text = font.render(f"Score: {score}", True, (255, 255, 255))
        health_text = font.render(f"Health: {health}", True, (255, 255, 255))
        name_text = font.render(f"Player: {name}", True, (200, 200, 255))
        
        screen.blit(score_text, (10, 10))
        screen.blit(health_text, (220, 40))
        screen.blit(name_text, (600, 10))
        
        # Game over check
        if health <= 0:
            # Save score
            conn.execute("INSERT INTO scores VALUES (?, ?)", (name, score))
            conn.commit()
            
            # Get top scores
            top_scores = conn.execute("SELECT name, score FROM scores ORDER BY score DESC LIMIT 5").fetchall()
            
            # Show score screen
            return show_score(name, score, top_scores)
        
        pygame.display.flip()
        clock.tick(60)

# Main program
def main():
    while True:
        # Get player name
        name = get_name()
        if not name:
            break
        
        # Play game
        play_again = play_game(name)
        if not play_again:
            break
    
    # Cleanup
    conn.close()
    pygame.quit()
    print("Thanks for playing!")

# Start game
if __name__ == "__main__":
    main()