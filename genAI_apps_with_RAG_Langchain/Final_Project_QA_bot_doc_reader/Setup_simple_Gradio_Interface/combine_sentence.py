import gradio as gr

def combine(a, b):
    return a + " " + b

demo = gr.Interface(
    fn=combine,
    inputs = [
        gr.Textbox(label="Input 1"),
        gr.Textbox(label="Input 2")
    ],
    outputs = gr.Textbox(label="Output")
)
demo.launch(server_name="127.0.0.1", server_port= 7860)

# Launch from my_env folder: : python Setup_simple_Gradio_Interface/combine_sentence.py