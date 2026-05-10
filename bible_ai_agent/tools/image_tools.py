from openai import OpenAI
from services.image_gen_service import ImageGenService

imageGenService = ImageGenService()

def createImage(prompt : str):
    print("Calling tool createImage")
    return imageGenService.generateImage(prompt=prompt)


def writeHTML(fileName : str, htmlStr : str):
    print(f"Calling writeHTML tool to write in {fileName}")
    with open(fileName, "w") as f:
        f.write(htmlStr)
    return {
        "status": f"written html to {fileName}"
    }