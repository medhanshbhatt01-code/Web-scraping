# Multi-Page Data Extraction Pipeline

## Overview

This project implements a structured web scraping workflow that extracts listing-style data from multi-page websites using automated pagination handling.

The extracted dataset is cleaned and exported into CSV format for analysis and downstream usage.

## Features

- Structured HTML parsing
- Automated pagination handling (scrolling / next-button navigation)
- Multi-page dataset extraction
- CSV export pipeline
- Reusable scraping logic for directory-style websites

## Tech Stack

Python
BeautifulSoup
Requests
CSV

## Workflow

Scraper → Parser → Pagination Handler → Dataset Export (CSV)

## Future Improvements

Add SQL storage support
Add FastAPI endpoint integration
Add scheduler automation
