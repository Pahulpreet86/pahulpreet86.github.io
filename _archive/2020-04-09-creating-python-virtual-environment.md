---
layout: post
title:  "Creating Virtual Environment in Python"
author: Pahul Preet Singh Kohli
categories: [Virtual Environment, Python] 
image: assets/images/virtual.jpeg
description: "Virtual Environment is a resource that helps keep the dependencies provided by various projects apart by developing independent python virtual environments."
comments: false
---


A **virtual environment** is a resource that keeps the dependencies of different projects apart by giving each project its own independent Python environment.

Suppose two projects on one machine need different versions of the same library. Installed globally, the second install replaces the first, so one project breaks. With a virtual environment per project, each version lands in its own environment. That is why it is good practice to create a new virtual environment for every Python software project.

##### Requirements
- python
- pip3

##### Steps to set up a Python virtual environment

Open a terminal and run:

- `$ pip3 install virtualenv`
- `$ virtualenv project --python=python3.7` — here `project` is the name of the virtual environment and `python3.7` is the Python version for the environment.
- `$ cd project`
- `$ source bin/activate` — activate the environment.
- `$ deactivate` — deactivate the environment.

While the environment is active, packages you install go into `project`, not the global installation, so the other project is untouched.
