from fastapi import FastAPI, Response
from fastapi.responses import HTMLResponse, JSONResponse, PlainTextResponse, FileResponse
from fastapi.encoders import jsonable_encoder
from tkinter import filedialog

app = FastAPI()


@app.get("/")
def read_root():
    html_content = "<h2>Hello world</h2>"
    return HTMLResponse(content=html_content)


@app.get("/about")
def about():
    return "about"


@app.get("/json")
def json():
    return JSONResponse(content={"message": "jsonResponse"})


@app.get("/res")
def response():
    data = "Hello__"
    return Response(content=data, media_type="text/plain")


@app.get("/plain")
def root():
    data = "Hello METANIT.COM"
    return PlainTextResponse(content=data)


@app.get("/text", response_class=PlainTextResponse)
def root_text():
    return "Hello METANIT.COM"


@app.get("/html", response_class=HTMLResponse)
def root_html():
    return "<h2>Hello METANIT.COM</h2>"


@app.get("/file1")
def open_file():
    return FileResponse("file.docx")


@app.get("/users/{name}/{age}")
def users(name, age):
    return {"user_name": name,
            "user_age": age}


@app.get("/file2")
def open_file_dialog():
    filename = filedialog.askopenfilename()
    return FileResponse(filename)
