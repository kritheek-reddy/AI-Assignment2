# Q1: Turing Test and CAPTCHA Implementation

**Author:** Kritheek (Roll No: SE24UCSE040)  
**Institution:** Mahindra University  

## Overview
This repository contains a conceptual implementation of a CAPTCHA verification system and a mock Turing Test environment. It demonstrates how automated systems differentiate humans from bots, and how a mediator architecture facilitates an imitation game.

## Architecture 
* **CAPTCHA:** Implements a localized Client-Server logic. The script generates a random state (the challenge), prompts the user (client interface), and validates the input against the known state.
* **Turing Test:** Implements a Mediator interface where the user acts as the Interrogator communicating with a masked "Entity A" (a simple reflex-based script) to determine its humanity.

## How to Run
1. Ensure Python 3.x is installed.
2. Run the script from your terminal: `python q1_captcha_turing.py`
3. Pass the CAPTCHA to gain access to the Turing Test interface.
