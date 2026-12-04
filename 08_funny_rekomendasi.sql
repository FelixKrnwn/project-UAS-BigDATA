SELECT
    recommendation,
    COUNT(*) AS total_review,

    COUNT(funny) AS review_dengan_data_funny,

    ROUND(AVG(funny), 2) AS rata_rata_funny,

    MAX(funny) AS funny_tertinggi,

    COUNTIF(funny > 0) AS review_dengan_reaksi_funny

FROM
    `caseprojectbigdata.steam_dataset.steam_reviews_clean`

GROUP BY
    recommendation

ORDER BY
    rata_rata_funny DESC;