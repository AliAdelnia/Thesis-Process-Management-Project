Title: Thesis Process Management

Objective: To manage the entire process of a thesis from start to finish.

Description: This project is a system for managing thesis processes for students and professors. Users can upload their documents and files into the system and track and manage them.

Features:

Student / Professor login

Request for course enrollment

Track the status of requests

Search in the thesis archive

Other features include defense requests, approval of defense requests by professors, and continuation of the thesis registration process up to archiving.

Prerequisites:

Python 3.8.8

colorama library

os library

datetime library

Internal modules used in the program: Files_module, Login_module, Professors_module, Students_module, Thesis_registration_module

Project Structure:

The project consists of 5 modules.

Login Module: For student and professor login to the system.

Files Module: This module is used to store data in JSON files and acts as the project's database.

Professors Module: Supports tasks related to professors, such as viewing requests, approving requests, recording grades, registering defense sessions, etc.

Students Module: Handles student tasks like course requests, defense requests, resubmission if a request is rejected, etc.

Final Thesis Registration Module: Handles tasks such as uploading images and PDFs, managing other thesis documents, searching, and archiving.

After the modules, there is the main program, where users can access their own menu and perform the tasks assigned to them.

There is also a separate file in which we create one PDF and two test images for full program testing.

Sample Project Functionality:

<img width="840" height="463" alt="Screenshot (1420)" src="https://github.com/user-attachments/assets/635fc5a5-1d89-406d-8475-7585c0fb1799" />

By selecting option 1, we enter the login page:

<img width="776" height="390" alt="Screenshot (1421)" src="https://github.com/user-attachments/assets/e80a3172-baba-4992-a6d8-250aa027b890" />

On this page, we enter the desired username and password:

<img width="1039" height="425" alt="Screenshot (1422)" src="https://github.com/user-attachments/assets/2edf4588-b79e-46a9-b12a-49460f03a787" />

If the username and password are correct, we enter the user menu.
