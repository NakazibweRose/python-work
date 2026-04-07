# Web development libraries in python
#  Web2py, Django, Flask, Pyramid etc
# Most common; Django, Flask
# django is not part of python
# Not every library is part of the python installer
# python PSF created a tool PIP  Package installer for python to help in installing any third party library 
#Django is highly structural and procedual
# Django follows step by step instructions
# Step 1 - Install Django using PIP (one time step) PIP-Package Installer for python
# The command for installation of django using PIP
# is python -m pip install django
# or pip install django (may not work on every computer ie. requires well configured computers)
# step2 - locate where the workspace/container folder for django projects 
# step3 - Create a Django project, we create a django project with this command
# python -m django startproject hammerproject
# That folder created and another one with the same name within the project folder called the configuration folder
# Another file called manage.py is created within the folder
# Step4 - Run a server to check whether our project is well configured (This command is rep)
# Command is python manage.py runserver (Command is skippable)
# Database is where we keep our text based data we capture from users
# Anything you input as a user in a browser or app etc, its collected or received by a backend language and it forwards the data into the database
# whenever a user sends data its kept in a database table in columns
#there is a column where emails are kept and the column of passwords and column of username etc, and if your data is not found in the database table it means you are not registered 
# Rows have general user input
# Columns have particular input
# databases store data in table form in row by column
# Every Django project comes with starting tables/functionalities eg. sessions, login, user registeration
# Step5- Migrate the table (custom tables) that come with django project
# python manage.py migrate
# install sQLite viewer


#How to create interfeces 
#creating a django application
#we write a command python manage.py startapp (the name of the application)
#in django, html files are called templetes css and js files are called static folders
#in django , html 
#a view is a function in django that returns a particular interfece