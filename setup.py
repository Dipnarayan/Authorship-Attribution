import cx_Freeze
from cx_Freeze import *
import os
os.environ['TCL_LIBRARY'] = "C:\\Users\\Dipnarayan Das\\AppData\\Local\\Programs\\Python\\Python36-32\\tcl\\tcl8.6"
os.environ['TK_LIBRARY'] = "C:\\Users\\Dipnarayan Das\\AppData\\Local\\Programs\\Python\\Python36-32\\tcl\\tk8.6"
includefiles = ["tcl86t.dll", "tk86t.dll",'ttkthemes',"database"]
setup(
    name = "UAIS",
    options = {'build_exe': {"excludes": ["sklearn.feature_extraction.text","cv2","PyQt5","scipy","sklearn"],'packages': ['multiprocessing.pool',"idna","numpy","re","itertools","math","random","csv","json","requests","matplotlib","pickle","operator","glob","psutil","ctypes","threading","ttkthemes","ttkwidgets","sys",'encodings', 'asyncio', 'jinja2','os','tkinter',"matplotlib.pyplot","ttkwidgets.autocomplete"],'include_files':includefiles}},
    version="1.0.0",

    author="Dipnarayan Das",
    author_email="dipnarayan.das35@gmail.com",
    executables=[
        Executable(
            "index.py",icon="icon.ico"
        ),
        Executable(
            "mdataset.py"
        ),
        Executable(
            "nlp.py"
        ),
        Executable(
            "nlpftest.py"
        ),
        Executable(
            "nothread.py"
        ),
        Executable(
            "out.py"
        ),
        Executable(
            "process.py"
        ),
        Executable(
            "csv_f.py"
        ),
        Executable(
            "trfortest.py"
        )
    ]
)