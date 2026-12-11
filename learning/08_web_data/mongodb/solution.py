# Строим фильтр в стиле запроса MongoDB (чистая логика, без сервера).
# Операторы запросов -> https://www.mongodb.com/docs/manual/reference/operator/query/
# PyMongo (для реальной работы) -> https://pymongo.readthedocs.io/

def build_filter(name=None, min_age=None, tags=None):
    query = {}
    if name is not None:
        query["name"] = name
    if min_age is not None:
        query["age"] = {"$gte": min_age}
    if tags:
        query["tags"] = {"$in": list(tags)}
    return query
