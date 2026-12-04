SELECT
    recommendation,
    COUNT(*) AS total_review,

    ROUND(AVG(helpful), 2) AS rata_rata_helpful,

    MAX(helpful) AS helpful_tertinggi,

    COUNTIF(helpful > 0) AS review_dengan_helpful

FROM
    `caseprojectbigdata.steam_dataset.steam_reviews_clean`

GROUP BY
    recommendation

ORDER BY
    rata_rata_helpful DESC;