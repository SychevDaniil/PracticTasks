select a.first_name, a.last_name FROM actor a
join film_actor fa on fa.actor_id = a.actor_id
join film f on f.film_id = fa.film_id
join film_category fc on fc.film_id = f.film_id
join category c on c.category_id = fc.category_id   
where c.name = 'Children'
limit 3         


