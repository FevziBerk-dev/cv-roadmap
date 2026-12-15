# Week 3 - Day 6: Mini Project - NumPy Image Grid Analyzer & Quiz

import numpy as np


def create_sample_image():
    """Creates a 6x6 synthetic grayscale image with a bright square inside."""
    img = np.full((6, 6), 40, dtype=np.uint8)
    img[1:5, 1:5] = 160
    img[2:4, 2:4] = 220
    return img


def show_image_and_stats(img):
    print(f"\nCurrent Image Grid (shape: {img.shape}, dtype: {img.dtype}):")
    print(img)
    print(
        f"Stats -> Min: {img.min()} | Max: {img.max()} | "
        f"Mean: {img.mean():.2f} | Std: {img.std():.2f}"
    )


def adjust_brightness(img, delta):
    return np.clip(img.astype(np.int16) + delta, 0, 255).astype(np.uint8)


def invert_image(img):
    return 255 - img


def crop_center(img):
    h, w = img.shape
    if h <= 2 or w <= 2:
        print("Image is already too small to crop further.")
        return img
    return img[1 : h - 1, 1 : w - 1]


def run_quiz():
    questions = [
        ("1. Which NumPy attribute returns the dimensions (rows, cols) of an array?: ", "shape"),
        ("2. In an 8-bit grayscale image, what number do you subtract a pixel from to invert it?: ", "255"),
        ("3. Which single-character operator performs matrix multiplication in NumPy?: ", "@"),
    ]
    score = 0
    print("\n--- Week 3 NumPy Quiz ---")
    for q, ans in questions:
        user_ans = input(q).strip().lower()
        if user_ans == ans:
            print("Correct!")
            score += 1
        else:
            print(f"Wrong! Correct answer: {ans}")
    print(f"Final Score: {score}/{len(questions)}")


def main():
    img = create_sample_image()
    print("=== CV Roadmap: Week 3 NumPy Image Grid Analyzer ===")

    while True:
        print(
            "\n[1] Show grid & stats  [2] Adjust brightness  [3] Invert  "
            "[4] Crop center  [5] Reset  [6] Week 3 Quiz  [7] Exit"
        )
        choice = input("Choose (1-7): ").strip()

        if choice == "1":
            show_image_and_stats(img)
        elif choice == "2":
            try:
                delta = int(input("Brightness change (e.g. 30 or -30): ").strip())
                img = adjust_brightness(img, delta)
                show_image_and_stats(img)
            except ValueError:
                print("Invalid input! Please enter a whole number like 30 or -20.")
        elif choice == "3":
            img = invert_image(img)
            show_image_and_stats(img)
        elif choice == "4":
            img = crop_center(img)
            show_image_and_stats(img)
        elif choice == "5":
            img = create_sample_image()
            print("Image reset to original 6x6 grid.")
            show_image_and_stats(img)
        elif choice == "6":
            run_quiz()
        elif choice == "7":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Please enter a number from 1 to 7.")


if __name__ == "__main__":
    main()