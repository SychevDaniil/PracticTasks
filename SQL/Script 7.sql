WITH rental_hours AS ( --CTE
    select 
        ci.city,
        cat.name AS category,
        SUM(EXTRACT(EPOCH FROM (r.return_date - r.rental_date)) / 3600) AS total_hours
    from city ci
    join address a USING(city_id) 
    join customer cu USING(address_id)  
    join rental r USING(customer_id)  
    join inventory i USING(inventory_id)  
    join film f USING(film_id)  
    join film_category fc USING(film_id) 
    join category cat USING(category_id)  
    where f.title LIKE 'A%' 
    GROUP BY ci.city, cat.name
),
max_hours AS (
    select 
        city,
        MAX(total_hours) AS max_total_hours
    from rental_hours
    GROUP BY city
)
select 
    rh.city,
    rh.category,
    ROUND(rh.total_hours ,2),
    case when rh.city like '%-%' then 'city-with-dash' else 'city-with-A' end as city_type
from rental_hours rh
join max_hours mh ON rh.city = mh.city AND rh.total_hours = mh.max_total_hours
ORDER BY rh.city
LIMIT 1
