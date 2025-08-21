Taskly scheduling app requirements
Installation Guide:
Please follow the steps below to install:
1. Download the zip file called "Taskly" attached to this email

2. Extract the zip file (right click the file and click extract all or open with your zip file extractor e.g. 7 zip, Archive Utility)

3. Ensure you have python installed go to your Terminal or Command Prompt and type in: python --version.

If python is installed, it will tell you the version and well done move on to the next step. If it is not, just go to this link: https://www.python.org/downloads/ and select the latest release and download it.

4. Check pip's version by typing into the Terminal or Command Prompt: pip --version. If it tells you the version, then it is installed successfully (part of Python Package). If it raises an error, that means you haven't downloaded it yet. You can download pip using the commands:
Mac/Unix: python -m pip download
Windows: py -m pip download

5. To download django use the command: 
Mac/Unix: python -m pip install Django
Windows: py -m pip install Django
To check the version i.e. to check whether it has downloaded successfully type: django-admin --version

6. To install all the relevant django modules run the following commands:
pip install django-filter
pip install djangorestframework
pip install django-bootstrap-v5

7. Now to run! Make sure you have your extracted Taskly folder in the documents directory

8. Go to the terminal and type in the following commands pressing enter after each one:
cd documents
cd Taskly
cd dj_prj

For Mac/Unix use:
python3 manage.py runserver

For Windows use:
py manage.py runserver

9. And finally go to http://127.0.0.1:8000/ on your search browser (eg. Chrome). The Taskly website should appear and this means that Taskly is successfully running on your web browser! Enjoy!