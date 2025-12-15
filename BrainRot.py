import tkinter as tk
from tkinter import messagebox
import pygame
import random


# Main simulation class
class BrainRotSimulator:
    def __init__(self, width, height, speed, num_objects):
        """Initialize the simulation with given parameters."""
        print(f"Initializing simulation with width={width}, height={height}, speed={speed}, num_objects={num_objects}")
        self.width = width
        self.height = height
        self.speed = speed
        self.num_objects = num_objects
        self.objects = []
        self.running = True
        self.images = {
            "rock": pygame.transform.scale(pygame.image.load("rock.png"), (40, 40)),
            "paper": pygame.transform.scale(pygame.image.load("paper.png"), (40, 40)),
            "scissors": pygame.transform.scale(pygame.image.load("scissors.png"), (40, 40)),
        }


    def create_objects(self):
        """Initialize objects with random positions, velocities, and types."""
        print("Creating objects...")
        for _ in range(self.num_objects):
            obj_type = random.choice(["rock", "paper", "scissors"])
            x = random.randint(20, self.width - 20)
            y = random.randint(20, self.height - 20)

            vx = random.randint(-self.speed, self.speed)
            while vx == 0:
                vx = random.randint(-self.speed, self.speed)

            vy = random.randint(-self.speed, self.speed)
            while vy == 0:
                vy = random.randint(-self.speed, self.speed)

            self.objects.append({"type": obj_type, "x": x, "y": y, "vx": vx, "vy": vy})
        print(f"Created {len(self.objects)} objects.")


    def update_objects(self):
        """Update the positions of objects and handle collisions."""
        #print("Updating objects...")
        for obj in self.objects:
            # Move object
            obj['x'] += obj['vx']
            obj['y'] += obj['vy']

            # Bounce off walls
            if obj['x'] <= 0 or obj['x'] >= self.width:
                obj['vx'] *= -1
                #print(f"Object {obj} bounced on X-axis.")
            if obj['y'] <= 0 or obj['y'] >= self.height:
                obj['vy'] *= -1
                #print(f"Object {obj} bounced on Y-axis.")

        # Check for collisions and apply rock-paper-scissors rules
        for i in range(len(self.objects)):
            for j in range(i + 1, len(self.objects)):
                obj1 = self.objects[i]
                obj2 = self.objects[j]
                if self.is_collision(obj1, obj2):
                    #print(f"Collision detected between {obj1} and {obj2}.")
                    self.resolve_collision(obj1, obj2)

        # Check if only one type of object remains
        remaining_types = set(obj['type'] for obj in self.objects)
        if len(remaining_types) == 1:
            winner = remaining_types.pop()
            print(f"Only one type remains: {winner} wins!")
            self.show_winner_window(winner)


    def is_collision(self, obj1, obj2):
        """Check if two objects collide."""
        distance = ((obj1['x'] - obj2['x'])**2 + (obj1['y'] - obj2['y'])**2)**0.5
        return distance < 20  # Collision radius


    def resolve_collision(self, obj1, obj2):
        """Resolve collision based on rock-paper-scissors rules."""
        rules = {
            "rock": "scissors",
            "scissors": "paper",
            "paper": "rock",
        }
        if rules[obj1['type']] == obj2['type']:
            #print(f"Object {obj2} transformed to {obj1['type']} due to collision.")
            obj2['type'] = obj1['type']
        elif rules[obj2['type']] == obj1['type']:
            #print(f"Object {obj1} transformed to {obj2['type']} due to collision.")
            obj1['type'] = obj2['type']


    def draw_objects(self, screen):
        """Draw all objects on the screen."""
        screen.fill((0, 0, 0))  # Clear screen
        for obj in self.objects:
            img = self.images[obj['type']]
            img_rect = img.get_rect(center=(int(obj['x']), int(obj['y'])))
            screen.blit(img, img_rect)
        pygame.display.flip()


    def show_winner_window(self, winner):
        """Show a window announcing the winner."""
        print(f"Displaying winner: {winner}")
        self.running = False
        pygame.quit()
        winner_root = tk.Tk()
        winner_root.title("Simulation Result")
        label = tk.Label(winner_root, text=f"{winner.capitalize()} have won!", font=("Arial", 16))
        label.pack(padx=20, pady=20)
        button = tk.Button(winner_root, text="OK", command=winner_root.destroy)
        button.pack(pady=10)
        winner_root.mainloop()


    def run(self):
        """Run the simulation."""
        print("Starting simulation...")
        pygame.init()
        screen = pygame.display.set_mode((self.width, self.height))
        pygame.display.set_caption("Brain Rot Simulator")
        clock = pygame.time.Clock()

        self.create_objects()

        while self.running:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    print("Quit event detected. Stopping simulation.")
                    self.running = False

            # Check if the screen exists before trying to update it
            if pygame.display.get_surface() is not None:
                self.update_objects()
                self.draw_objects(screen)

            clock.tick(60)  # 60 FPS

        pygame.quit()
        print("Simulation ended.")


# GUI for setting parameters
def start_simulation():
    """Start the simulation with parameters from the GUI."""
    try:
        print("Fetching parameters from GUI...")
        width = int(entry_width.get())
        height = int(entry_height.get())
        speed = int(entry_speed.get())
        num_objects = int(entry_objects.get())

        if width <= 0 or height <= 0 or speed <= 0 or num_objects <= 0:
            raise ValueError

        print(f"Parameters fetched: width={width}, height={height}, speed={speed}, num_objects={num_objects}")
        
        root.destroy()  # Close the GUI
        simulator = BrainRotSimulator(width, height, speed, num_objects)
        simulator.run()

    except ValueError:
        print("Invalid input detected in GUI.")
        messagebox.showerror("Invalid Input", "Please enter valid positive integers for all fields.")


# Build GUI
root = tk.Tk()
root.title("Brain Rot Simulator Settings")

# Labels and entries
label_width = tk.Label(root, text="Window Width:")
label_width.grid(row=0, column=0, padx=10, pady=5)
entry_width = tk.Entry(root)
entry_width.grid(row=0, column=1, padx=10, pady=5)
entry_width.insert(0, "800")

label_height = tk.Label(root, text="Window Height:")
label_height.grid(row=1, column=0, padx=10, pady=5)
entry_height = tk.Entry(root)
entry_height.grid(row=1, column=1, padx=10, pady=5)
entry_height.insert(0, "800")

label_speed = tk.Label(root, text="Object Speed:")
label_speed.grid(row=2, column=0, padx=10, pady=5)
entry_speed = tk.Entry(root)
entry_speed.grid(row=2, column=1, padx=10, pady=5)
entry_speed.insert(0, "4")

label_objects = tk.Label(root, text="Number of Objects:")
label_objects.grid(row=3, column=0, padx=10, pady=5)
entry_objects = tk.Entry(root)
entry_objects.grid(row=3, column=1, padx=10, pady=5)
entry_objects.insert(0, "50")

# Start button
start_button = tk.Button(root, text="Go!", command=start_simulation)
start_button.grid(row=4, column=0, columnspan=2, pady=10)

# Run GUI
print("Starting GUI...")
root.mainloop()
print("GUI closed.")
