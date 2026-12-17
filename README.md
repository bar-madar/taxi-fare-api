<div dir="rtl">

# חיזוי מחיר נסיעה במונית

כמה תעלה נסיעה במונית בניו יורק? המודל למד מנסיעות אמיתיות, והשרת מחזיר מחיר לפי מרחק ומשך נסיעה.

</div>

![predict](images/predict.png)

<div dir="rtl">

## הרצה

מתוך תיקיית הפרויקט:

</div>

```
python -m pip install -r requirements.txt
python -m uvicorn server:app --reload
```

<div dir="rtl">

דף הבדיקה של השרת:

</div>

```
http://127.0.0.1:8000/docs
```

<div dir="rtl">

## הנתונים

נסיעות במוניות הצהובות, מהאתר הרשמי של רשות המוניות של ניו יורק:

</div>

[NYC Taxi & Limousine Commission, Trip Record Data](https://www.nyc.gov/site/tlc/about/tlc-trip-record-data.page)

```
yellow taxi, September 2026     3,876,044 trips
after cleaning                  2,342,097 trips
random sample in data.csv          20,000 trips
```

<div dir="rtl">

בניקוי נשארו רק נסיעות במחיר רגיל, בלי ערכים לא הגיוניים כמו מחיר שלילי. בכל נסיעה שלוש עמודות:

</div>

```
Distance   miles
Duration   minutes
Fare       dollars (the value to predict)
```

<div dir="rtl">

## המודל

רגרסיה ליניארית. המונה במונית מחשב מחיר לפי מרחק וזמן, ולכן קו ישר מתאים כאן. זאת הנוסחה שהמודל למד:

</div>

```
Fare = 2.21 + 2.49 * Distance + 0.53 * Duration
```

<div dir="rtl">

שמונים אחוז מהנסיעות שימשו לאימון, ועשרים אחוז לבדיקה. השוואה של שלוש אפשרויות על נסיעות הבדיקה:

</div>

```
Linear, distance only                MAE 3.18   R2 0.887
Linear, distance + duration          MAE 0.76   R2 0.989   <- chosen
Random Forest, distance + duration   MAE 0.56   R2 0.991
```

<div dir="rtl">

היער האקראי מדויק יותר רק בעשרים סנט בממוצע, אבל אי אפשר לכתוב אותו כנוסחה פשוטה.

## הדיוק

</div>

```
MAE              0.76 dollars            average size of the error
Error up to 2$   92.5% of the trips
R2               0.989                   1 is perfect, 0 is guessing the average
```

![accuracy](images/accuracy.png)

<div dir="rtl">

המודל פחות מדויק בנסיעות ארוכות, כי רוב הנתונים הם נסיעות קצרות בעיר. הטעות הממוצעת לפי מרחק:

</div>

```
up to 2 miles   0.49 dollars
2-5 miles       0.82 dollars
5-10 miles      1.46 dollars
10-30 miles     2.53 dollars
```

<div dir="rtl">

## בדיקה על נסיעות חדשות

חמש נסיעות אמיתיות שלא נמצאות בקובץ הנתונים, עם המודל שנטען מהקובץ השמור:

</div>

```
Distance   Duration   Actual   Predicted   Error
   10.63       20.8     42.2       39.80   -2.40
    0.48        6.4      7.2        6.83   -0.37
   16.05       30.5     63.2       58.49   -4.71
   11.76       19.8     46.4       42.08   -4.32
    1.43       19.4     17.7       16.15   -1.55
```

<div dir="rtl">

## נתיבים בשרת

</div>

```
GET /                                   how to use the API
GET /predict?distance=5&duration=20     predicted fare
GET /model                              what the model learned
```

<div dir="rtl">

מרחק או זמן מחוץ לטווח של נתוני האימון מחזירים שגיאה:

</div>

![error](images/error.png)

<div dir="rtl">

## הערכה אישית

**מה עבד טוב:** מודל פשוט של שלושה מספרים הגיע לטעות של פחות מדולר בממוצע, ואפשר לבדוק כל חיזוי שלו ביד. הדיוק גבוה כי המונה עצמו מחשב את המחיר מאותם שני נתונים שהמודל מקבל.

**מגבלות:** בנסיעות ארוכות המודל פחות מדויק, כי רוב הנתונים הם נסיעות קצרות בעיר. בנוסף, צריך לדעת מראש כמה זמן תימשך הנסיעה, והמחיר לא כולל טיפ, אגרות ותוספות.

**מה הייתי משפר:** מודל נפרד לנסיעות מעל עשרה מייל. בבדיקה במחברת האימון הוא הוריד את הטעות בנסיעות האלה:

</div>

```
2.53 dollars   ->   1.85 dollars
```

<div dir="rtl">

אפשר גם לחבר את השרת לשירות מפות, כדי לקבל את המרחק והזמן לפי כתובות.

## קבצים

</div>

| File | |
|---|---|
| `collect_data.py` | downloads the trips, cleans them, saves `data.csv` |
| `data.csv` | the sample of 20,000 trips |
| `train.ipynb` | trains the model, accuracy and charts, saves `model.pkl` |
| `model.pkl` | the saved model |
| `test.ipynb` | loads `model.pkl` and tests it on new trips |
| `server.py` | FastAPI server |
