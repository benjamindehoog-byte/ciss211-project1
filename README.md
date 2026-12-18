# CIS 211 Project 1: AI-Assisted Learning Portfolio

## Purpose

This portfolio demonstrates my development of programming skills in Python and Streamlit, with an emphasis on financial applications. It is intended for students and individuals interested in business technology.

## Application Pages

- **Home:** Introduction, technical skills, and learning profile.
- **Coursework:** Summaries of Labs 4 and 5 and the programming concepts developed through these assignments.
- **Event Planner:** An interactive campus event budget calculator that estimates costs, applies discounts, evaluates budget constraints, and visualizes cost components.

## Event Planner Features

- Adjustable attendance, refreshment packages, room selection, and budget.
- Automatic 10% refreshment discount for events with 50 or more attendees.
- Fixed room fees and real-time cost calculations.
- Budget status, cost breakdown table, and optional chart.
- Expandable explanation of pricing and calculation rules.

## Live Application

https://cis211-learningportfolio-bdh.streamlit.app/

## Project Files

- `app.py`: Streamlit interface, navigation, and application pages.
- `planner.py`: Pricing dictionaries and calculation functions.
- `requirements.txt`: Application dependencies.
- `test_planner.py`: Supplied automated calculation tests.
- `PROJECT_SPEC.md`: Supplied project specifications.
- `README.md`: Project documentation.

## Running the Application

Install the required dependencies:

```sh
python -m pip install -r requirements.txt
```

Launch the application:

```sh
python -m streamlit run app.py --server.address 0.0.0.0 --server.port 8501
```

In GitHub Codespaces, open forwarded port 8501.

## Testing

Run the supplied automated tests:

```sh
python -m unittest -v test_planner.py
```

All 12 automated tests passed during development. The application was also tested manually using the eight supplied numerical scenarios, an additional test case, and local interface checks.

## Credits and AI Assistance

The original starter files, project specifications, and automated tests were supplied through CIS 211.

GitHub Copilot assisted with code generation, implementation, and interface improvements. ChatGPT assisted with conceptual explanations, troubleshooting, testing guidance, and documentation.

## Limitations

The event planner uses fictional pricing and is intended for educational purposes only. It does not book events, process payments, authenticate users, or save customer records.

AI assistance was used during development. The application does not require an AI subscription or model API key to run.