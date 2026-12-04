SELECT
    recommendation,
    COUNT(*) AS total_review,
    ROUND(AVG(hours_played), 2) AS rata_rata_jam
FROM
    `caseprojectbigdata.steam_dataset.steam_reviews_clean`
GROUP BY
    recommendation
ORDER BY
    rata_rata_jam DESC;