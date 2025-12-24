# CMIDS-Explorer: Media Influence on Christian Doctrines
### PGDE Research Project Data Visualization Dashboard

## 📌 Project Overview
This repository contains the analytical framework and interactive dashboard for the research project: 
**"The Influence of Media Content on Secondary School Students' Understanding and Practice of Christian Doctrines in Olorunsogo LGA, Oyo State."**

The project aims to bridge the gap between traditional educational research and modern data science by providing a transparent, interactive way to explore the relationship between media consumption and religious socialization among Senior Secondary School (SSS) students.

## 🚀 Key Features
- **Interactive Filtering:** Filter survey results by Student Class (SSS I - III) and Gender.
- **Automated Statistical Analysis:** Real-time calculation of Pearson Correlation Coefficients ($r$) and P-values.
- **Doctrinal Knowledge Assessment:** Visualization of students' performance on core Christian theological concepts.
- **Responsive Design:** Built with Streamlit for accessibility on both mobile and desktop devices.

## 🛠️ Technical Architecture
This project is built using a modular Python architecture:
- **Frontend:** [Streamlit](https://streamlit.io/)
- **Data Manipulation:** [Pandas](https://pandas.pydata.org/)
- **Visualizations:** [Plotly Express](https://plotly.com/python/)
- **Statistical Testing:** [SciPy Stats](https://scipy.org/)

### Folder Structure
- `/data`: Contains the research dataset (CSV format).
- `/modules`: Contains custom Python scripts for statistical logic (`stats_logic.py`) and chart generation (`visualizer.py`).
- `app.py`: The main application entry point.

## 📊 How to Run Locally
1. Clone this repository:
   ```bash
   git clone https://github.com/https://github.com/simplyade/Oyo-CRS-Research.git
   
   ## 📄 License
This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details. 
Usage is restricted to academic and non-commercial purposes as part of a PGDE qualification.