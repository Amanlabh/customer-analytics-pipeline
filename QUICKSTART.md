# Quick Start Guide

Get up and running with the Data Science project in 5 minutes!

## 🚀 Quick Setup

### Step 1: Install Dependencies
```bash
pip install -r requirements.txt
```

### Step 2: Run the Complete Pipeline
```bash
python main.py
```

That's it! The script will:
1. ✅ Generate sample data automatically
2. ✅ Process and clean the data
3. ✅ Store data in SQL database
4. ✅ Run SQL analytics
5. ✅ Train ML models

## 📚 Learning Path

### Beginner: Start Here
1. **Run the main pipeline**: `python main.py`
2. **Explore the data**: Check `data/processed/processed_data.csv`
3. **View SQL results**: Output is displayed in the terminal
4. **Check trained models**: Look in `models/` directory

### Intermediate: Dive Deeper
1. **Study the code**:
   - `data_pipeline.py` - Learn data processing
   - `database_setup.py` - Understand SQL operations
   - `ml_pipeline.py` - Explore ML concepts

2. **Run SQL examples**:
   ```bash
   python sql_examples.py
   ```

3. **Modify the code**:
   - Change data cleaning logic
   - Add new SQL queries
   - Experiment with different ML models

### Advanced: Customize
1. **Add your own data**:
   - Place CSV/JSON files in `data/raw/`
   - Modify `data_pipeline.py` to match your schema

2. **Extend functionality**:
   - Add more data sources
   - Implement new ML models
   - Create visualizations

## 🎯 Key Files to Understand

| File | Purpose | What You'll Learn |
|------|---------|-------------------|
| `data_pipeline.py` | Data processing | ETL, cleaning, transformation |
| `database_setup.py` | SQL operations | Database design, queries |
| `ml_pipeline.py` | Machine learning | Model training, evaluation |
| `sql_examples.py` | SQL practice | Advanced SQL queries |

## 💡 Tips

- **First time?** Just run `python main.py` and observe the output
- **Want to learn SQL?** Run `python sql_examples.py` to see various query patterns
- **Curious about ML?** Check `ml_pipeline.py` to see how models are trained
- **Want to experiment?** Modify the sample data size in `generate_sample_data.py`

## 🐛 Troubleshooting

**Issue**: `ModuleNotFoundError`
- **Solution**: Run `pip install -r requirements.txt`

**Issue**: Database file not found
- **Solution**: Run `python main.py` - it will create everything automatically

**Issue**: No data to process
- **Solution**: The script auto-generates sample data on first run

## 📖 Next Steps

1. Read the full `README.md` for detailed documentation
2. Explore each Python file to understand the implementation
3. Modify the code to work with your own data
4. Add new features and experiment!

---

**Happy Learning! 🎓**

