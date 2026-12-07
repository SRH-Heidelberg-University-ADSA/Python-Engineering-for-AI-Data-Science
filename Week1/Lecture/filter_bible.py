# Open the file   lazy loading
# file object
# loop
# apply_filter
# condition
#    store_db


def begin_coroutine(func):
    def wrapper(*args, **kwargs):
        result = func(*args, **kwargs)
        next(result)
        return result

    return wrapper


def data_pipeline_start(file, next_stage):
    while True:
        line = file.readline()
        if not line:
            break
        next_stage.send(line)


@begin_coroutine
def filter_word(keyword, next_stage):
    while True:
        line = yield
        if keyword in line:
            next_stage.send(line)


@begin_coroutine
def db_insert():
    while True:
        line = yield
        print(f"insering {line} in db")


file = open(
    "/Users/D068192/dev/codes/git/srh/python/advanced-python/Python-Engineering-for-AI-Data-Science/Week1/Lecture/bible.txt"
)

data_pipeline_start(file, filter_word("God", db_insert()))
