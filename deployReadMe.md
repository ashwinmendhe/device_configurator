
## link
https://www.codewithharry.com/blogpost/django-deploy-nginx-gunicorn

## install below packages
pip3 install gunicorn
sudo ufw allow 8000

## for testing 
python3 manage.py runserver 0.0.0.0:8000

## for production
gunicorn --bind 0.0.0.0:8000 softwareTag.wsgi

/home/ubuntu/venv/bin/gunicorn --bind 0.0.0.0:8000 softwareTag.wsgi

 
## to open gunicorn file 
sudo vim /etc/systemd/system/gunicorn.service


## install gunicorn file
gunicorn.service
gunicorn.socket
sudo vim /etc/systemd/system/gunicorn.socket
sudo vim /etc/systemd/system/gunicorn.service




## start and enable gunicorn
sudo systemctl start gunicorn.socket
sudo systemctl enable gunicorn.socket


## open and install nginx files
sudo vim /etc/nginx/sites-available/softwareTag
## for nginx https secure server

cd /etc/nginx/sites-available/
sudo vi operation.mozark.ai.conf
## activate configurations

sudo ln -s /etc/nginx/sites-available/softwareTag /etc/nginx/sites-enabled/
sudo systemctl restart nginx

sudo service nginx restart
sudo service gunicorn restart



## activate all once
sudo systemctl daemon-reload
sudo systemctl restart gunicorn
sudo systemctl restart nginx



## stop 
sudo systemctl stop nginx
sudo systemctl stop gunicorn
sudo systemctl disable nginx
sudo systemctl disable gunicorn


## start
sudo nginx -t

sudo systemctl restart nginx
sudo systemctl restart gunicorn
sudo systemctl enable nginx
sudo systemctl enable gunicorn

sudo ln -s /etc/nginx/sites-available/softwareTag /etc/nginx/sites-enabled/


## Django working
How it works (simplified flow)

Client → Browser sends an HTTP request.

Web server (e.g., Nginx) → Receives the request and forwards it to a WSGI server.

WSGI server (Gunicorn, uWSGI, etc.) → Calls your Python app using the WSGI standard.

Python app → Processes the request (via Django/Flask/etc.) and returns a response.

WSGI server → Sends the response back to the web server.

Web server → Returns it to the client’s browser.




## for fatapi config 
https://chatgpt.com/c/68c28502-2bd0-8322-a53b-0bd52b1b54ed


## For running fastapi
fastapi dev main.py

# For running 2nd way
uvicorn main:app --reload

uvicorn → This is an ASGI server (Asynchronous Server Gateway Interface).

Unlike WSGI, which is synchronous, ASGI supports async, which is why FastAPI (async-first framework) uses it.

Uvicorn is lightweight and optimized for async Python apps.

## For nginx log 
sudo tail -f /var/log/nginx/error.log
sudo tail -f /var/log/nginx/access.log

curl -k https://operation.mozark.ai/static/admin/css/base.css



## for collecting static images

python3 manage.py collectstatic


## Comarison WSGI vs ASGI (your case)

Gunicorn + WSGI = Good for Django/Flask (synchronous apps).

Uvicorn + ASGI = Best for FastAPI (asynchronous, real-time apps).


## Modern Django (≥ 3.0)

Django introduced ASGI support to handle async features (like WebSockets, long-polling, async views).

Now you’ll also see an asgi.py file in a new Django project, similar to wsgi.py:

## MongoDB with mixed/unstructured data → Possible in Django using MongoEngine (schema-flexible) or Motor (async driver).

Async support → Django supports async views, but ORM is still sync. For async DB work, you need external libs (e.g., Motor for Mongo).