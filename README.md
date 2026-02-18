# Emergency-Resources-Dispatch

Project Description
-------------------

This Python program is designed to classify user requests into different demand levels and apply a filtering rule based on the user's name.
The program:
Takes multiple numeric request values as input.
Takes the user’s name.
Calculates a special value called PLI (Personalized Logic Index) using the length of the user’s name.
Categorizes each request into:
Low Demand (1–20)
Moderate Demand (21–50)
High Demand (Above 50)
No Demand (0)
Invalid (Negative values)

How It Works
-------------

The user enters the number of requests.
The program stores all request values in a list.
The user enters their name.
Spaces are removed from the name.
The length of the name is calculated.
PLI is calculated using:
PLI = Length of Name % 3
Based on the PLI value:
If PLI = 0 → All Low demand requests are removed.
If PLI = 1 → All High demand requests are removed.
If PLI = 2 → Both Low and High demand requests are removed.
Filtering only happens if total valid requests are more than 2.
The program displays:
Requests before filtering
Requests after filtering
Total valid requests
Number of removed requests

Purpose
--------

This assignment demonstrates:
Use of loops
Conditional statements
List operations
String manipulation
Logical filtering
Basic personalization logic
It helps in understanding how data can be categorized and dynamically filtered based on user-specific conditions.
