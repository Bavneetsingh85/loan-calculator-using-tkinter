# Loan Calculator using Tkinter

A simple and user-friendly GUI-based loan calculator built with Python and Tkinter. Calculate your monthly EMI (Equated Monthly Installment), total payment, and total interest with ease.

## Features

- **User-Friendly Interface**: Clean and intuitive GUI designed with Tkinter
- **Easy Calculations**: Calculate loan details instantly
- **Input Fields**:
  - Loan Amount (₹)
  - Annual Interest Rate (%)
  - Loan Term (Years)
- **Output Results**:
  - Monthly EMI (Equated Monthly Installment)
  - Total Payment Amount
  - Total Interest Paid
- **Clear Button**: Reset all fields and calculations with one click
- **Error Handling**: Input validation with user-friendly error messages

## Prerequisites

- Python 3.x
- Tkinter (usually comes bundled with Python)

## Installation

1. Clone the repository:
```bash
git clone https://github.com/Bavneetsingh85/loan-calculator-using-tkinter.git
cd loan-calculator-using-tkinter
```

2. Ensure Python 3.x is installed on your system.

## Usage

Run the application:
```bash
python loan_calculator.py
```

### Steps to Use:

1. Enter the **Loan Amount** (in ₹)
2. Enter the **Annual Interest Rate** (in %)
3. Enter the **Loan Term** (in Years)
4. Click the **Calculate** button
5. View the results:
   - Monthly EMI
   - Total Payment
   - Total Interest
6. Click the **Clear** button to reset and start over

## How It Works

The calculator uses the standard EMI formula:

```
EMI = [P × r × (1 + r)^n] / [(1 + r)^n - 1]
```

Where:
- **P** = Principal (Loan Amount)
- **r** = Monthly Interest Rate (Annual Rate / 12 / 100)
- **n** = Number of Months (Years × 12)

**Total Payment** = EMI × Number of Months  
**Total Interest** = Total Payment - Principal

## Screenshot

The application features a clean blue-themed interface with:
- Input fields for loan parameters
- Calculate and Clear buttons
- Result display area with formatted currency values

## File Structure

```
loan-calculator-using-tkinter/
├── README.md
└── loan_calculator.py
```

## Technologies Used

- **Python 3.x**: Programming language
- **Tkinter**: GUI framework for the user interface

## Error Handling

The application includes error handling for:
- Non-numeric input values
- Invalid data types
- Empty fields

## Contributions

Contributions are welcome! Feel free to submit issues or pull requests to improve the calculator.

## License

This project is open source and available under the MIT License.

## Author

Created by [Bavneetsingh85](https://github.com/Bavneetsingh85)

## Future Enhancements

- [ ] Add amortization schedule (monthly breakdown)
- [ ] Export results to PDF/CSV
- [ ] Support for different currency symbols
- [ ] Loan comparison feature
- [ ] Advanced options (down payment, processing fees)

---

**Enjoy calculating your loan details!** 💰
