# Poll Results Visualizer

A comprehensive Python application for analyzing and visualizing survey/poll results with interactive dashboards and detailed insights generation.

## Features

- **Data Loading & Validation**: Robust data loading with comprehensive validation and error handling
- **Data Cleaning**: Automated data cleaning pipeline with missing value handling and data type validation
- **Statistical Analysis**: Comprehensive statistical analysis including correlation analysis and demographic insights
- **Interactive Visualizations**: Rich visualizations using matplotlib, seaborn, and plotly
- **Web Dashboard**: Interactive Streamlit dashboard for exploring survey results
- **NPS Calculation**: Net Promoter Score calculation and visualization
- **Automated Reporting**: Generate insights reports and visual summaries

## Project Structure

```
poll-results-visualizer/
│
├── data/
│   ├── raw/survey_data.csv          # Raw survey data
│   └── processed/cleaned_data.csv    # Cleaned and processed data
│
├── notebooks/
│   └── eda.ipynb                     # Exploratory data analysis notebook
│
├── src/
│   ├── data_loader.py                # Data loading and validation
│   ├── data_cleaning.py              # Data cleaning pipeline
│   ├── analysis.py                   # Statistical analysis
│   ├── visualization.py              # Data visualization
│   └── dashboard.py                  # Streamlit dashboard
│
├── reports/
│   ├── insights.md                   # Generated insights report
│   └── visualizations/               # Generated charts and plots
│
├── config.py                         # Configuration settings
├── requirements.txt                  # Python dependencies
├── README.md                         # This file
└── .gitignore                        # Git ignore file
```

## Installation

1. **Clone the repository**:
   ```bash
   git clone <repository-url>
   cd poll-results-visualizer
   ```

2. **Create a virtual environment**:
   ```bash
   python -m venv venv
   
   # Windows
   venv\Scripts\activate
   
   # macOS/Linux
   source venv/bin/activate
   ```

3. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

## Usage

### Data Preparation

1. Place your raw survey data in `data/raw/survey_data.csv`
2. The data should contain these columns:
   - `respondent_id`: Unique identifier for each respondent
   - `age`: Age of the respondent
   - `gender`: Gender of the respondent
   - `location`: Location of the respondent
   - `satisfaction`: Satisfaction score (1-5 scale)
   - `recommendation`: Recommendation likelihood score (1-5 scale)
   - `comments`: Text comments/feedback

### Running the Analysis

1. **Clean and process data**:
   ```python
   from src.data_loader import DataLoader
   from src.data_cleaning import DataCleaner
   
   # Load raw data
   loader = DataLoader()
   raw_data = loader.load_raw_data()
   
   # Clean data
   cleaner = DataCleaner()
   cleaned_data = cleaner.clean_data(raw_data)
   
   # Save cleaned data
   cleaner.save_cleaned_data(cleaned_data, "data/processed/cleaned_data.csv")
   ```

2. **Generate analysis and insights**:
   ```python
   from src.analysis import SurveyAnalyzer
   from src.visualization import SurveyVisualizer
   
   # Load cleaned data
   data = loader.load_processed_data()
   
   # Perform analysis
   analyzer = SurveyAnalyzer()
   insights = analyzer.generate_insights_summary(data)
   
   # Create visualizations
   visualizer = SurveyVisualizer()
   saved_plots = visualizer.create_dashboard(data)
   ```

### Interactive Dashboard

Launch the interactive Streamlit dashboard:

```bash
streamlit run src/dashboard.py
```

The dashboard provides:
- Overview with key metrics
- Satisfaction analysis by demographics
- Demographic breakdowns
- Net Promoter Score visualization
- Detailed statistical analysis

### Jupyter Notebook

For exploratory data analysis, use the provided notebook:

```bash
jupyter notebook notebooks/eda.ipynb
```

## Configuration

The application uses `config.py` for configuration settings. You can modify:

- Data paths and directories
- Analysis parameters (satisfaction scales, age ranges)
- Visualization settings (colors, figure sizes)
- NPS calculation thresholds

## Data Format

### Expected CSV Structure

```csv
respondent_id,age,gender,location,satisfaction,recommendation,comments
1,25,Male,Urban,4,5,"Great experience overall"
2,34,Female,Suburban,3,4,"Good but could be better"
3,45,Male,Rural,5,5,"Excellent service"
```

### Data Requirements

- **respondent_id**: Unique integer identifier
- **age**: Integer between 18-100
- **gender**: String (e.g., "Male", "Female", "Other")
- **location**: String (e.g., "Urban", "Suburban", "Rural")
- **satisfaction**: Integer 1-5 (1=Very Dissatisfied, 5=Very Satisfied)
- **recommendation**: Integer 1-5 (1=Very Unlikely, 5=Very Likely)
- **comments**: String (can be empty)

## Features in Detail

### Data Cleaning Pipeline

- Duplicate removal based on respondent_id
- Missing value handling with appropriate strategies
- Data type validation and conversion
- Range validation for numeric fields
- Text standardization for categorical fields

### Statistical Analysis

- Descriptive statistics for all numeric variables
- Correlation analysis between variables
- Demographic segmentation analysis
- Net Promoter Score calculation
- Satisfaction trend analysis

### Visualizations

- Satisfaction distribution histograms
- Box plots by demographic categories
- Age vs satisfaction scatter plots
- NPS gauge charts
- Correlation heatmaps
- Demographic comparison dashboards

### Dashboard Features

- Real-time data exploration
- Interactive filtering and segmentation
- Key performance indicators
- Trend analysis
- Export capabilities

## Development

### Running Tests

```bash
pytest tests/
```

### Code Formatting

```bash
black src/
flake8 src/
```

### Adding New Features

1. Follow the existing code structure
2. Add appropriate tests
3. Update documentation
4. Consider backward compatibility

## Troubleshooting

### Common Issues

1. **Data Loading Errors**:
   - Check CSV file format and column names
   - Ensure file encoding is UTF-8
   - Verify file permissions

2. **Visualization Errors**:
   - Install required dependencies: `pip install matplotlib seaborn plotly`
   - Check data types and missing values

3. **Dashboard Issues**:
   - Ensure Streamlit is installed: `pip install streamlit`
   - Check port availability (default: 8501)

### Getting Help

1. Check the logs for detailed error messages
2. Verify data format matches expected structure
3. Ensure all dependencies are installed
4. Check configuration settings in `config.py`

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests for new functionality
5. Submit a pull request

## License

This project is licensed under the MIT License - see the LICENSE file for details.

## Changelog

### Version 1.0.0
- Initial release
- Core data processing and analysis features
- Interactive Streamlit dashboard
- Comprehensive visualization suite
- Automated reporting capabilities

## Support

For support and questions:
- Create an issue in the repository
- Check the documentation
- Review the example notebooks

---

**Built with Python, Pandas, Streamlit, and Plotly**
