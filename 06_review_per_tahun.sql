WITH base_data AS (
    SELECT
        date,
        REGEXP_EXTRACT(
            date,
            r'(19[0-9]{2}|20[0-9]{2})'
        ) AS tahun
    FROM
        `caseprojectbigdata.steam_dataset.steam_reviews_clean`
)

SELECT
    tahun,
    COUNT(*) AS total_review
FROM
    base_data
WHERE
    tahun IS NOT NULL
GROUP BY
    tahun
ORDER BY
    tahun;