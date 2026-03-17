import psycopg2

# connection
conn = psycopg2.connect(
    host="localhost",
    database="Jonathan_Semantic_Scholar",   
    user="postgres",             
    password="rajveer123",     
    port="5432"
)

cursor = conn.cursor()

# query
## cursor.execute("SELECT * FROM authors;")
cursor.execute("SELECT * FROM papers;")
## cursor.execute("SELECT DISTINCT author_id FROM co_author_relations;")

jon_list = {"48426429", "2237141740", "144608597", "146717821", "2326656480", '2274943414', '2279753241', '2351185141'};
jon_list_str = '(\'' + "\', \'".join(jon_list) + '\')'
print(jon_list_str)
for jon in jon_list:
    #search for the co_authors
    cursor.execute("""
    SELECT DISTINCT co_author_id FROM co_author_relations  WHERE author_id = '%s'
    """ % str(jon))
    co_authors = cursor.fetchall()


    for co_author in co_authors:
        cursor.execute("""
        SELECT DISTINCT author_id, co_author_id
        FROM co_author_relations
             WHERE author_id = '%s' AND co_author_id IN %s AND co_author_id <> '%s'""" %
             (co_author[0], jon_list_str, jon))
        rows = cursor.fetchall()

        for row in rows:
            print(jon + " " + str(row))
        #for each co_author, see if they co-authored with another of the jons



cursor.close()
conn.close()

print("Database connected successfully!")