
import gradio as gr

def bubble_sort_visualizer(input_str):
    """
    Takes a comma-separated string of numbers, sorts them using Bubble Sort,
    and returns the execution steps.
    """
    # 1. Input Processing
    try:
        # Parse string input into a list of integers
        num_list = [int(x.strip()) for x in input_str.split(',')]
    except ValueError:
        return "Error: Invalid input. Please enter numbers separated by commas.", []

    steps = []
    n = len(num_list)
    steps.append(f"Initial State: {num_list}")

    # 2. Bubble Sort Algorithm
    for i in range(n):
        swapped = False
        
        # Traverse the array from 0 to n-i-1
        for j in range(0, n - i - 1):
            if num_list[j] > num_list[j + 1]:
                # Swap if the current element is greater than the next
                num_list[j], num_list[j + 1] = num_list[j + 1], num_list[j]
                swapped = True
                steps.append(f"Swapped {num_list[j+1]} & {num_list[j]} -> {num_list}")
        
        # Optimization: If no swaps occurred, the list is already sorted
        if not swapped:
            break
            
    steps.append(f"Sorted: {num_list}")
    
    # Return log steps and final result
    return "\n".join(steps), num_list

# 3. UI Configuration
with gr.Blocks() as demo:
    gr.Markdown("# Bubble Sort Visualizer")
    gr.Markdown("Enter a list of numbers to visualize the sorting process.")
    
    with gr.Row():
        with gr.Column():
            input_text = gr.Textbox(
                label="Input Numbers", 
                placeholder="e.g.: 64, 34, 25, 12"
            )
            sort_btn = gr.Button("Sort", variant="primary")
        
        with gr.Column():
            log_output = gr.Textbox(label="Process Log", lines=10)
            final_output = gr.Textbox(label="Final Result")

    sort_btn.click(
        fn=bubble_sort_visualizer, 
        inputs=input_text, 
        outputs=[log_output, final_output]
    )

if __name__ == "__main__":
    demo.launch()
