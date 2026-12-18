WITH resultados AS (
    SELECT local AS equipo, goles_local AS gf, goles_visitante AS gc
    FROM partidos
    WHERE goles_local IS NOT NULL AND goles_visitante IS NOT NULL
    UNION ALL
    SELECT visitante AS equipo, goles_visitante AS gf, goles_local AS gc
    FROM partidos
    WHERE goles_local IS NOT NULL AND goles_visitante IS NOT NULL
)
SELECT
    equipo AS equipo,
    COUNT(*) AS pj,
    SUM(CASE WHEN gf > gc THEN 1 ELSE 0 END) AS pg,
    SUM(CASE WHEN gf = gc THEN 1 ELSE 0 END) AS pe,
    SUM(CASE WHEN gf < gc THEN 1 ELSE 0 END) AS pp,
    SUM(gf) AS gf,
    SUM(gc) AS gc,
    SUM(gf - gc) AS dg,
    SUM(CASE WHEN gf > gc THEN 3 WHEN gf = gc THEN 1 ELSE 0 END) AS pts
FROM resultados
GROUP BY equipo
ORDER BY pts DESC, dg DESC, gf DESC, equipo ASC;