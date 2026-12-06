
-- *SECTION 1-Revenue & Publisher Insights*-- 

SELECT * FROM games_description;
SELECT count(*) FROM games_description; -- total number of games-- 
SELECT genre FROM games_description;

SELECT
CASE genre
 WHEN genre = 'Actioned' THEN 'Action'
 WHEN genre = 'Strategies' THEN 'Strategy'
 Else genre
 END
 FROM games_description;
 
-- TOTAL REVENUE-- 
-- Total Revenue of each game--
 
SELECT
gd.game_name,
gr.Number_of_Purchases,
gr.Unit_Price,
gr.Number_of_Purchases * gr.Unit_Price AS total_revenue
FROM games_description AS gd
INNER JOIN
games_revenue AS gr
ON gd.game_id = gr.game_id;


-- Top 5 games by revenue-- 

SELECT
gd.game_name,
gr.Number_of_Purchases,
gr.Unit_Price,
gr.Number_of_Purchases * gr.Unit_Price AS total_revenue 
FROM games_description AS gd
INNER JOIN
games_revenue AS gr
ON gd.game_id = gr.game_id
ORDER BY total_revenue DESC
LIMIT 5;


-- Top 3 genres-- 

SELECT
gd.genre,
SUM(gr.Number_of_Purchases * gr.Unit_Price) AS total_revenue 
FROM games_description AS gd
INNER JOIN
games_revenue AS gr
ON gd.game_id = gr.game_id
GROUP BY gd.genre
ORDER BY total_revenue DESC
LIMIT 3;


-- Most generated Revenue year

SELECT
gd.year_released,
SUM(gr.Number_of_Purchases * gr.Unit_Price) AS total_revenue 
FROM games_description AS gd
INNER JOIN
games_revenue AS gr
ON gd.game_id = gr.game_id
GROUP BY gd.year_released
ORDER BY total_revenue DESC
LIMIT 1;


-- Publisher Insights-- 
SELECT
gd.publisher,
SUM(gr.Number_of_Purchases * gr.Unit_Price) AS total_revenue 
FROM games_description AS gd
INNER JOIN
games_revenue AS gr
ON gd.game_id = gr.game_id
GROUP BY gd.publisher
ORDER BY total_revenue DESC
LIMIT 5;

-- Additional RESEARCH QUERY (percentage of publisher)-- 

SELECT
    SUM(top5.total_revenue) AS top5_revenue,
    ROUND(
        100.0 * SUM(top5.total_revenue)
        / (SELECT SUM(Number_of_Purchases * Unit_Price) FROM games_revenue),
        2
    ) AS pct_of_total_revenue
FROM (
    SELECT
        gd.publisher,
        SUM(gr.Number_of_Purchases * gr.Unit_Price) AS total_revenue
    FROM games_description AS gd
    INNER JOIN games_revenue AS gr
           ON gd.game_id = gr.game_id
    GROUP BY gd.publisher
    ORDER BY total_revenue DESC
    LIMIT 5
) AS top5;









