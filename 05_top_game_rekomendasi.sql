SELECT
    game_name,
    COUNT(*) AS total_review,

    SUM(
        CASE
            WHEN recommendation = 'Recommended' THEN 1
            ELSE 0
        END
    ) AS review_positif,

    ROUND(
        SAFE_DIVIDE(
            SUM(
                CASE
                    WHEN recommendation = 'Recommended' THEN 1
                    ELSE 0
                END
            ),
            COUNT(*)
        ) * 100, 2
    ) AS persentase_positif

FROM
    `caseprojectbigdata.steam_dataset.steam_reviews_clean`

GROUP BY
    game_name

HAVING
    COUNT(*) >= 100

ORDER BY
    persentase_positif DESC,
    total_review DESC

LIMIT 10;