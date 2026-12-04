SELECT
    COUNT(*) AS total_review,

    COUNT(DISTINCT game_name) AS total_game,

    COUNTIF(
        recommendation = 'Recommended'
    ) AS total_recommended,

    COUNTIF(
        recommendation = 'Not Recommended'
    ) AS total_not_recommended,

    ROUND(
        AVG(hours_played), 2
    ) AS rata_rata_jam_bermain,

    ROUND(
        AVG(helpful), 2
    ) AS rata_rata_helpful,

    ROUND(
        AVG(funny), 2
    ) AS rata_rata_funny

FROM
    `caseprojectbigdata.steam_dataset.steam_reviews_clean`;