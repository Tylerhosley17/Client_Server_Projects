# Client_Server_Projects

# Grazioso Salvare Dashboard – CS 340 Portfolio

## Project Overview

In CS 340, I worked on a project for Grazioso Salvare, an organization that wanted a better way to review animal shelter records and identify dogs that might be good candidates for search-and-rescue training. The work was split into two projects. In Project One, I set up a MongoDB database and created a Python module to manage the animal records. In Project Two, I used that module to connect the database to an interactive dashboard so the information could be easier to search and understand.

## How do I write programs that are maintainable, readable, and adaptable?

One thing I learned from these projects is how important it is to keep different parts of a program organized. In Project One, I created an `AnimalShelter` class in `animal_shelter.py` with separate methods for creating, reading, updating, and deleting records. Instead of putting database commands throughout the dashboard code, I could use those methods whenever I needed information from MongoDB.

This was especially helpful in Project Two because I could focus on the dashboard without having to rebuild the database connection. It also made troubleshooting easier because I could test the CRUD operations on their own before using them in another part of the program. In the future, I could reuse this same approach for other applications that need to search or manage records. I would just need to adjust the database details and the information being collected.

## How do I approach a problem as a computer scientist?

I usually start by breaking the requirements into smaller pieces and figuring out how they will work together. With Grazioso Salvare, I first needed to understand what information was available in the animal shelter data and how it could be used to find possible rescue dogs. I imported the data into MongoDB, wrote and tested the CRUD methods, and then used that work as the foundation for the dashboard.

Project Two felt different from some of my earlier assignments because I had to think more about the person who would actually use the program. It was not enough for the database queries to work. The dashboard also needed to present the results in a useful way, with filters, a data table, and visual information that made the records easier to review. I had to test how the different pieces worked together and make adjustments when something did not behave as expected.

For future projects, I would take a similar approach: review the client's needs, plan the database structure, build and test one part at a time, and check the finished program from the user's perspective. I would also pay close attention to data quality, since even a working application can give misleading results if the underlying records are incorrect or duplicated.

## What do computer scientists do, and why does it matter?

Computer scientists use technology to solve problems and make information more useful. That can involve writing code, organizing data, finding errors, or designing tools that help people make decisions. This project helped me see how those responsibilities connect to a real organization's work.

For Grazioso Salvare, manually sorting through a large number of animal shelter records would take time. A dashboard connected to a searchable database can make it easier to narrow down the records and focus on dogs that meet the organization's search-and-rescue criteria. It does not make the final decision about which dogs should be trained, but it gives the organization a more practical way to review the available information. To me, that is what makes this type of work valuable: building something that is useful beyond just getting the code to run.

## Project Files

- `animal_shelter.py` – Project One Python CRUD module used to connect to MongoDB.
- `ProjectOneTestScript.ipynb` – Project One notebook used to test create, read, update, and delete operations.
- Project Two dashboard notebook – Final dashboard code with the data table, filters, and visualizations.
- Project Two README Word document – Documentation for the completed dashboard.
