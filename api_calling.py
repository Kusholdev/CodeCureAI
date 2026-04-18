from google import genai
from dotenv import load_dotenv;
import os



# load the envirenment variable
load_dotenv()

my_api_key=os.getenv("Gemini_api_key")


# 
# initializing the client
client=genai.Client(api_key=my_api_key)


#Issue finding of the bug
def img_bug_generator(image):
    prompt="""
You are a professional AI Debugger. 
Look at the code in this image and identify the issue of the bugs.

"""
    response = client.models.generate_content(
        model="gemini-3-flash-preview",
        contents=[image,prompt],
        )
    return response.text 


# Hint or solution with code
def hint_sol_code_generator(image,section):
    prompt = f"""
You are a professional AI Debugger. 
I have uploaded an image of my code. 

Your task is to provide: {section}.

Instructions:
1. Identify the bugs in the code image.
2. If the user wants 'Hints', describe the errors and guide them toward the fix without giving the full code.
3. If the user wants 'Solution with code', provide the fully corrected code block and a brief explanation.
4. Format your response using clear Markdown and emojis.
"""   
    response = client.models.generate_content(
        model="gemini-3-flash-preview",
        contents=[image,prompt],
        )
    return response.text 

