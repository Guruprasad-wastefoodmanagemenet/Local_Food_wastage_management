QUERIES = {
 '1. Providers & Receivers count by city': "SELECT p.City AS City, COUNT(DISTINCT p.Provider_ID) AS Provider_Count, (SELECT COUNT(DISTINCT Receiver_ID) FROM receivers r WHERE r.City=p.City) AS Receiver_Count FROM providers p GROUP BY p.City ORDER BY p.City;",
 '5. Total quantity available across all providers': "SELECT SUM(Quantity) AS Total_Available_Quantity FROM food_listings;"
}
