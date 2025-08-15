# Item location processor

## Introduction
This project processes text input that describes the location of items in a closet from unstructured format to structured data using Chat GPT 4. 

## Prerequisites
- Python 3.11 or higher
- Node.js and npm (for React frontend)
- OpenAI API key

## Installation

### Backend Setup
1. Navigate to the backend directory:
```bash
cd backend
```

2. Create a virtual environment and activate it:
```bash
python3 -m venv .venv
source .venv/bin/activate # On Windows, use: .\.venv\Scripts\activate
```

3. Install the required dependencies:
```bash
pip install -r requirements.txt
```

4. Set up your OpenAI API key:
```bash
export OPENAI_API_KEY='your-api-key-here'  # On Windows, use: set OPENAI_API_KEY=your-api-key-here
```

### Frontend Setup
1. Navigate to the frontend directory:
```bash
cd frontend
```

2. Install the required dependencies:
```bash
npm install
```

3. Start the development server:
```bash
npm start
```

## Usage
The backend provides an API endpoint that accepts text file and returns structured data. The frontend provides a interface for submitting text files and viewing the structured results.
![Alt text](relative%20path/assets/sample.png?raw=true "Sample")

The following Example input will return the Result which is more structured and database friendly.

Example Input
```
1. blue denim jacket - top shelf, far left
2) Red silk scarf middle drawer under belts
three pairs of black socks stuffed in the back of the 2nd drawer
Green hiking backpack on the floor behind shoe rack
Winter gloves (black leather) on the right side of coat hanger
folded yoga pants bottom shelf next to sweaters
White t-shirt on hanger, between grey hoodie and plaid shirt
Pair of tan loafers: shoe rack, row 2
```


Result
```
blue denim jacket 1 piece top shelf, far left
red silk scarf 1 piece middle drawer under belts
black socks 3 pairs back of the 2nd drawer
green hiking backpack 1 piece floor behind shoe rack
winter gloves 1 pair right side of coat hanger
yoga pants 1 piece bottom shelf next to sweaters
white t-shirt 1 piece on hanger, between grey hoodie and plaid shirt
tan loafers 1 pair shoe rack, row 2
```