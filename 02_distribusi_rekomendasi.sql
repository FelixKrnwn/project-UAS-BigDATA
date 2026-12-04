SELECT
    recommendation,
    COUNT(*) AS total_review,
    ROUND(
        COUNT(*) * 100.0 /
        SUM(COUNT(*)) OVER(), 2
    ) AS persentase
FROM
    `caseprojectbigdata.steam_dataset.steam_reviews_clean`
GROUP BY
    recommendation
ORDER BY
    total_review DESC;