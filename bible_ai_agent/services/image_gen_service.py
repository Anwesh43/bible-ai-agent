from openai import OpenAI
import base64
from dotenv import load_dotenv

load_dotenv()

class ImageGenService:
    def __init__(self):
        self.client = OpenAI()
    
    def generateImage(self, prompt: str):
        response = self.client.responses.create(
            model = "gpt-5.4-mini",
            input = prompt,
            tools = [{"type": "image_generation"}]
        )
        image_data = [
            output.result
            for output in response.output
            if output.type == "image_generation_call"
        ]
        promptParts = prompt.split(" ")
        fileName = f"{"_".join(promptParts[:2])}.png"
        if len(image_data) > 0:
            img = image_data[0]
            with open(fileName, "wb") as f:
                f.write(base64.b64decode(img))

        return {
            "fileName": fileName,
            "imageId": response.id 
        }
    

if __name__ == "__main__":
    imageGenService = ImageGenService()
    imageGenService.generateImage("A realistic image of cat wearing sunglasses playing football")