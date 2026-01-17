from fastapi import APIRouter, Request, Depends
from fastapi.responses import HTMLResponse
from jinja2 import Environment, FileSystemLoader

from api.dependencies import get_current_user, get_movie_filters, get_movie_service
from services import MovieService

router = APIRouter(prefix="", tags=["movies"])

env = Environment(loader=FileSystemLoader("api/templates"))


@router.get("/movies", response_class=HTMLResponse)
async def movies_page(
    request: Request,
    user: dict = Depends(get_current_user),
    movie_service: MovieService = Depends(get_movie_service),
    filters=Depends(get_movie_filters)
):
    """Страница с фильмами"""
    paginated_result = movie_service.get_movies_with_filters(filters)
    
    filter_options = movie_service.get_filter_options()
    
    current_filters = {
        'q': filters.q or '',
        'type': filters.type or '',
        'rating': filters.rating or '',
        'listed_in': filters.listed_in or '',
        'page': filters.page,
        'per_page': filters.per_page
    }
    
    def build_url_with_params(**kwargs):
        params = dict(request.query_params)
        params.update(kwargs)
        
        filtered_params = {k: v for k, v in params.items() if v not in (None, '')}
        
        query_string = '&'.join([f"{k}={v}" for k, v in filtered_params.items()])
        
        if query_string:
            return f"/movies?{query_string}"
        return "/movies"
    
    template = env.get_template("movies.html")
    return HTMLResponse(template.render(
        movies=paginated_result.items,
        filters=filter_options,
        current_filters=current_filters,
        total_count=paginated_result.total,
        total_pages=paginated_result.total_pages,
        page=paginated_result.page,
        per_page=paginated_result.per_page,
        build_url=build_url_with_params,
        user=user
    ))