from services.base_http_client import BaseHTTPClient 
from dotenv import load_dotenv 
import os 
load_dotenv()

class BibleService:
    def __init__(self):
        self.client = BaseHTTPClient(os.environ["BIBLE_BASE_PATH"])
    
    def getBibles(self):
        return self.client.getCall("bibles")
    
    def getBooksInBible(self, bibleId : int):
        return self.client.getCall(f"bibles/{bibleId}/books")

    def getBibleChaptersInBook(self, bibleId : int, bookId : int):
        return self.client.getCall(f"bibles/{bibleId}/books/{bookId}/chapters")
    
    def getVersesInChapterBook(self, bibleId: int, bookId : int, chapterId : int):
        data = self.client.getCall(f"bibles/{bibleId}/books/{bookId}/chapters/{chapterId}/verses")
        result = []
        for d in data:
            result.append(d["text"])
        return result
    
    def getBibleVerseOfTheDay(self, bibleId: int):
        return self.client.getCall(f"bibles/{bibleId}/verse-of-the-day")