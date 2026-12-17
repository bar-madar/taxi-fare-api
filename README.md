<div dir="rtl">

# חיזוי מחיר נסיעה במונית

מודל שלומד מנסיעות אמיתיות במוניות של ניו יורק, ושרת שמחזיר מחיר חזוי לפי מרחק ומשך נסיעה.

## קבצים

</div>

| File | |
|---|---|
| `collect_data.py` | downloads the trips, cleans them, saves `data.csv` |
| `data.csv` | 20,000 trips: Distance (miles), Duration (minutes), Fare ($) |
| `train.ipynb` | trains the model, accuracy and charts, saves `model.pkl` |
| `model.pkl` | the saved model |
| `test.ipynb` | loads `model.pkl` and tests it on new trips |
| `server.py` | FastAPI server |

<div dir="rtl">

## הרצה

</div>

```
python -m pip install -r requirements.txt
python -m uvicorn server:app --reload
```

<div dir="rtl">

## נתיבים

</div>

```
GET /                                   how to use the API
GET /predict?distance=5&duration=20     predicted fare
GET /model                              what the model learned
GET /docs                               test page of FastAPI
```

![predict](images/predict.png)

<div dir="rtl">

מרחק או זמן מחוץ לטווח של נתוני האימון מחזירים שגיאה:

</div>

![error](images/error.png)

<div dir="rtl">

## דיוק

הבדיקה נעשתה על ארבעת אלפים נסיעות שהמודל לא ראה באימון.

</div>

```
Fare = 2.21 + 2.49 * Distance + 0.53 * Duration

MAE            0.76 $
Error up to 2$ 92.5% of the trips
R2             0.989
```

![accuracy](images/accuracy.png)

<div dir="rtl">

## מקור הנתונים

</div>

[NYC Taxi & Limousine Commission, Trip Record Data](https://www.nyc.gov/site/tlc/about/tlc-trip-record-data.page), yellow taxi, September 2026
