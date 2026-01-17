# Shear-and-Bending-Diagrams

A Python application with a simple Tkinter interface that allows users to input beam length, load intensity, and load type (UDL, Point Load, Non-Uniform Load, or Multiple Loads).  
It then generates **Shear Force** and **Bending Moment Diagrams** using `matplotlib`.

## Features
- User-friendly **GUI** built with Tkinter.
- Supports different load types:
  - Uniformly Distributed Load (UDL)
  - Point Load (at midspan)
  - Non-Uniform Load (triangular distribution)
  - Multiple Loads (two point loads at L/3 and 2L/3)
- Plots **Shear Force Diagram (SFD)** and **Bending Moment Diagram (BMD)**.
- Error handling for invalid inputs.

## 🛠️ Requirements
Make sure you have Python 3 installed.  
Install the required libraries:

```bash
pip install numpy matplotlib
```

## Usage
- Clone the repository
  ``` bash
  git clone https://github.com/your-username/BeamDiagramsProject.git
  cd BeamDiagramsProject
  ```
- Run the application
  ```bash
  python beam_diagram.py
  ```
- Enter:
  Beam Length(m)
  Load Intensity/Magnitude(kN or kN/m)
  Load Type(select from dropdown)
  (By default the position of multiple loads and non-uniform loads are at center.)
  
-Click Generate Diagrams: plots will appear.

## Example
  Beam Length: 10 m
  Load Intensity: 5 kN/m
  Load Type: UDL
  This will generate the shear and bending moment diagrams for a simply supported beam under a uniformly distributed load.

## Contributing
Pull requests are welcome! For major changes, please open an issue first to discuss what you’d like to change.


