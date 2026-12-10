import tkinter as tk
import random

WIDTH = 600
HEIGHT = 400
SIZE = 20

class SnakeGame:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("Snake Game")
        self.root.resizable(False, False)
        
        self.canvas = tk.Canvas(self.root, width=WIDTH, height=HEIGHT, bg="black")
        self.canvas.pack()
        
        self.root.bind("<Key>", self.change_direction)
        
        self.reset_game()
        self.loop()
        self.root.mainloop()

    def reset_game(self):
        self.canvas.delete("all")
        self.snake = [(100, 100), (80, 100), (60, 100)]
        self.direction = "Right"
        self.next_direction = "Right"
        self.score = 0
        
        self.score_text = self.canvas.create_text(50, 20, text="Score: 0", fill="white", font=("Arial", 14, "bold"))
        self.spawn_food()
        self.game_over_flag = False

    def spawn_food(self):
        while True:
            self.food = (
                random.randint(0, (WIDTH - SIZE) // SIZE) * SIZE,
                random.randint(0, (HEIGHT - SIZE) // SIZE) * SIZE
            )
            if self.food not in self.snake:
                break
        self.food_item = self.canvas.create_rectangle(
            self.food[0], self.food[1], self.food[0] + SIZE, self.food[1] + SIZE, fill="red", outline="red"
        )

    def change_direction(self, event):
        key = event.keysym
        if key == "Escape":
            self.root.destroy()
            return
        if self.game_over_flag:
            if key in ["Return", "space"]:
                self.reset_game()
            return
            
        opposites = {"Up": "Down", "Down": "Up", "Left": "Right", "Right": "Left"}
        if key in opposites and key != opposites[self.direction]:
            self.next_direction = key

    def loop(self):
        if not self.game_over_flag:
            self.direction = self.next_direction
            head_x, head_y = self.snake[0]
            
            if self.direction == "Up":
                head_y -= SIZE
            elif self.direction == "Down":
                head_y += SIZE
            elif self.direction == "Left":
                head_x -= SIZE
            elif self.direction == "Right":
                head_x += SIZE
                
            new_head = (head_x, head_y)
            
            if (head_x < 0 or head_x >= WIDTH or 
                head_y < 0 or head_y >= HEIGHT or 
                new_head in self.snake):
                self.game_over_flag = True
                self.canvas.create_text(
                    WIDTH // HEIGHT * 150, HEIGHT // 2 - 20, 
                    text="GAME OVER", fill="red", font=("Arial", 28, "bold")
                )
                self.canvas.create_text(
                    WIDTH // HEIGHT * 150, HEIGHT // 2 + 20, 
                    text="Press ENTER to Restart", fill="white", font=("Arial", 14)
                )
            else:
                self.snake.insert(0, new_head)
                if new_head == self.food:
                    self.score += 1
                    self.canvas.itemconfig(self.score_text, text=f"Score: {self.score}")
                    self.canvas.delete(self.food_item)
                    self.spawn_food()
                else:
                    self.snake.pop()
                
                self.canvas.delete("snake")
                for x, y in self.snake:
                    self.canvas.create_rectangle(x, y, x + SIZE, y + SIZE, fill="green", outline="black", tag="snake")
                    
        self.root.after(100, self.loop)

SnakeGame()