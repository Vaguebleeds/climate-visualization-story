# 🌍 Climate Change: A Data Visualization Story

> **CodeMore Data Science Internship — Week 3, Task 4: Data Visualization and Storytelling**

This project uses **Matplotlib** and **Seaborn** to create compelling visualizations that tell the story of climate change — from rising global temperatures to melting Arctic ice, from CO₂ emissions to extreme weather events.

---

## 📖 The Story

| Chapter | Title | Key Question |
|---------|-------|-------------|
| 1 | The World is Getting Hotter | How have global temperatures changed since 1880? |
| 2 | Who's Emitting? | How have CO₂ emissions shifted across regions? |
| 3 | The Cause and Effect | What's the relationship between CO₂ and temperature? |
| 4 | The Rising Tide | How much has sea level risen, and what's projected? |
| 5 | The Melting North | What's happening to Arctic sea ice? |
| 6 | Nature Strikes Back | Are extreme weather events increasing? |

---

## 📊 Visualizations

### 1. Global Temperature Anomalies (1880–2024)
![Temperature Anomalies](visualizations/01_temperature_anomalies.png)

Color-coded bar chart where **blue = below baseline** and **red = above baseline**. The shift from blue-dominant to red-dominant bars powerfully illustrates the warming trend. A cubic trend line shows the accelerating rate of change.

### 2. CO₂ Emissions by Region (1960–2024)
![CO₂ Emissions](visualizations/02_co2_emissions_region.png)

Stacked area chart showing how emissions have shifted — Asia's dramatic surge contrasts with Europe's decline, telling the story of industrialization patterns across the globe.

### 3. CO₂ Concentration vs. Temperature (1960–2024)
![CO₂ vs Temperature](visualizations/03_co2_vs_temperature.png)

Dual-axis chart revealing the striking correlation between rising CO₂ levels and temperature anomalies, with key milestone annotations (Keeling Curve, Rio Summit, Paris Agreement).

### 4. Sea Level Rise (1993–2050)
![Sea Level Rise](visualizations/04_sea_level_rise.png)

Line chart with future projections showing the accelerating rate of sea level rise, with uncertainty ranges for projected values through 2050.

### 5. Arctic Sea Ice Decline (1979–2024)
![Arctic Sea Ice](visualizations/05_arctic_sea_ice.png)

September minimum and March maximum extent trends with polynomial fits, annotated with the record low and the "ice-free" threshold that scientists warn about.

### 6. Extreme Weather Events by Decade
![Extreme Weather](visualizations/06_extreme_weather.png)

Grouped bar chart showing the dramatic increase across all types of extreme events, with a total trend line on a secondary axis.

### 7. Climate Dashboard Summary
![Dashboard](visualizations/07_climate_dashboard.png)

Comprehensive dashboard combining all indicators into a single view with key statistics — designed for at-a-glance understanding of the climate crisis.

---

## 📂 Project Structure

```
climate-visualization-story/
├── data/
│   ├── create_dataset.py                    # Script to generate datasets
│   ├── global_temperature_anomalies.csv     # Temperature data (1880-2024)
│   ├── co2_emissions_by_region.csv          # Regional CO₂ emissions (1960-2024)
│   ├── co2_concentration.csv                # Mauna Loa CO₂ (1960-2024)
│   ├── sea_level_rise.csv                   # Sea level data (1993-2024)
│   ├── arctic_sea_ice.csv                   # Arctic ice extent (1979-2024)
│   └── extreme_weather_events.csv           # Extreme events (1980-2024)
├── visualizations/
│   ├── 01_temperature_anomalies.png
│   ├── 02_co2_emissions_region.png
│   ├── 03_co2_vs_temperature.png
│   ├── 04_sea_level_rise.png
│   ├── 05_arctic_sea_ice.png
│   ├── 06_extreme_weather.png
│   └── 07_climate_dashboard.png
├── visualizations.py                        # Main visualization script
├── create_presentation.py                   # PowerPoint presentation generator
├── Climate_Change_Visualization_Story.pptx  # Final presentation (12 slides)
└── README.md                                # This file
```

---

## 🛠 Tools & Technologies

- **Python 3.x** — Core programming language
- **Matplotlib** — Primary visualization library
- **Seaborn** — Statistical data visualization enhancements
- **Pandas** — Data manipulation and analysis
- **NumPy** — Numerical computations
- **python-pptx** — Automated presentation generation

---

## 🎨 Design Choices

### Why These Visualization Types?

| Data Type | Chart Type | Reasoning |
|-----------|-----------|-----------|
| Temperature over time | Color-coded bars | Each year is a distinct data point; color encodes positive/negative anomalies |
| Regional emissions | Stacked area | Shows both total and composition changes over time |
| CO₂ vs Temperature | Dual-axis line | Reveals correlation between two related metrics with different scales |
| Sea level | Line with projection | Historical trend + future uncertainty range |
| Arctic ice | Dual line + fill | Compares min/max extent with trend visualization |
| Extreme events | Grouped bar by decade | Aggregates annual variability into clear decade-over-decade trends |
| Summary | Dashboard grid | Combines all indicators for quick overview |

### Color Palette

- **Dark theme** (`#0D1B2A` background) for high contrast and visual impact
- **Red** for warming/danger indicators
- **Cyan** for water/ice indicators  
- **Orange/Yellow** for CO₂/emissions
- **Green** for action/hope elements

---

## 📌 Key Findings

1. **Temperature** has risen over 1.2°C since pre-industrial times; the Paris +1.5°C limit is fast approaching
2. **Asia** now accounts for the majority of global CO₂ emissions, with China and India driving the surge
3. **CO₂ and temperature** show an unmistakable correlation — every ppm of CO₂ matters
4. **Sea level** is rising at an accelerating rate (>3 mm/year) with significant implications for coastal communities
5. **Arctic sea ice** is declining at ~13% per decade, risking ice-free summers within decades
6. **Extreme weather events** have tripled in frequency since the 1980s, with heatwaves and wildfires showing the steepest increases

---

## 🚀 How to Run

1. **Clone the repository:**
   ```bash
   git clone https://github.com/username/climate-visualization-story.git
   cd climate-visualization-story
   ```

2. **Install dependencies:**
   ```bash
   pip install pandas numpy matplotlib seaborn python-pptx
   ```

3. **Generate the datasets:**
   ```bash
   python data/create_dataset.py
   ```

4. **Create the visualizations:**
   ```bash
   python visualizations.py
   ```

5. **Generate the presentation:**
   ```bash
   python create_presentation.py
   ```

---

## 📚 Data Sources

Datasets are modeled after publicly available data from:

- **NASA GISS** — Global Surface Temperature Analysis
- **Global Carbon Project** — Regional CO₂ Emission Estimates
- **NOAA** — Sea Level Rise Satellite Measurements
- **NSIDC** — Arctic Sea Ice Extent Data
- **EM-DAT / Munich Re** — Extreme Weather Events Database
- **Scripps/NOAA** — Mauna Loa CO₂ Observatory

---

*Created for CodeMore Data Science Internship — Week 3, Task 4: Data Visualization and Storytelling*
