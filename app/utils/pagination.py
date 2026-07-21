import math


def paginate(
    page,
    limit,
    total
):

    return {

        "page": page,

        "limit": limit,

        "total_records": total,

        "total_pages": math.ceil(total / limit)

    }