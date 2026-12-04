SELECT
    game_name,
    COUNT(*) AS total_review,
    ROUND(AVG(hours_played), 2) AS rata_rata_jam,
    ROUND(
        AVG(
            CASE
                WHEN recommendation = 'Recommended'
                THEN 1.0
                ELSE 0.0
            END
        ) * 100, 2
    ) AS persentase_rekomendasi
FROM
    `caseprojectbigdata.steam_dataset.steam_reviews_clean`
GROUP BY
    game_name
ORDER BY
    total_review DESC
LIMIT 10;