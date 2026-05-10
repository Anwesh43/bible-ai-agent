from services.bible_service import BibleService

bibleService = BibleService()

def getBibles():
    print("Calling getBibles tool")
    return bibleService.getBibles()

def getBooksInBible(bibleId : int):
    print(f"Calling getBooksInBible tool {bibleId}")
    return bibleService.getBooksInBible(bibleId)

def getBibleChapterInBook(bibleId: int, bookId: int):
    print(f"Calling getBibleChapterInBook tool {bibleId} {bookId}")
    return bibleService.getBibleChaptersInBook(bibleId=bibleId, bookId = bookId)

def getVersesInChapterBook(bibleId : int, bookId: int, chapterId: int):
    print(f"Calling getVersesInChapterBook tool {bibleId} {bookId} {chapterId}")
    return bibleService.getVersesInChapterBook(bibleId=bibleId, bookId=bookId, chapterId=chapterId)

def getBibleVerseOfTheDay(bibleId: int):
    print(f"Calling getBibleVerseOfTheDay {bibleId}")
    return bibleService.getBibleVerseOfTheDay(bibleId=bibleId)