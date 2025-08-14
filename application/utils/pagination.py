from flask import request, jsonify # Import request to read URL query parameters and jsonify to send JSON responses

# Paginate a SQLAlchemy query and serialize results to JSON
def paginate_query(query, schema, default_per_page=10):

    # Get 'page' query parameter as int, default is 1
    page = request.args.get('page', 1, type=int)

    # Get 'per_page' query parameter as int, defaulting to default_per_page
    per_page = request.args.get('per_page', default_per_page, type=int)

    # Paginate query results by page and per_page; do not error if page is out of range
    paginated = query.paginate(page=page, per_page=per_page, error_out=False)

    # Return paginated results as JSON including items, total count, total pages, and current page number
    return jsonify({
        "items": schema.dump(paginated.items, many=True),
        "total": paginated.total,
        "pages": paginated.pages,
        "current_page": paginated.page
    })