import redis

r = redis.Redis(host='redis', port='6379', decode_responses=True)

def encode_base62(n):
    chars = '0123456789abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ'
    if n == 0:  return  chars[0]
    res = []
    while n > 0:
        n, rem = divmod(n, 62)
        res.append(chars[rem])
    res.reverse()
    return ''.join(res)


def create_short_url(long_url):
    url_id = r.incr('url_id')
    short_code = encode_base62(url_id)
    
    r.hset(f"url:{short_code}", mapping={
        "long_url": long_url,
        "clicks": 0
    })

    return short_code
 

