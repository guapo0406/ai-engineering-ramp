def main():
   filename = input("What is the file name?\nResponse: ")
   mimetype = getmimetype(filename)
   print(mimetype)

def getmimetype(filename):
    sanitizedFilename = sanitize(filename)
    if(sanitizedFilename.endswith(".gif")):
        return "image/gif"
    if(sanitizedFilename.endswith(".jpg") or sanitizedFilename.endswith("jpeg")):
        return "image/jpeg"
    if(sanitizedFilename.endswith(".png")):
        return "image/png"
    if(sanitizedFilename.endswith(".pdf")):
        return "application/pdf"
    if(sanitizedFilename.endswith(".txt")):
        return "text/plain"
    if(sanitizedFilename.endswith(".zip")):
        return "application/zip"
    return "application/octet-stream"

def sanitize(input):
    return input.strip().lower()

main()