class VectorDBClient:
    def __init__(self, db_url):
        self.db_url = db_url
        # Initialize the connection to the vector database here

    def insert_vector(self, vector, metadata):
        # Code to insert a vector into the database with associated metadata
        pass

    def query_vector(self, query_vector, top_k=5):
        # Code to query the vector database and return the top_k results
        pass

    def delete_vector(self, vector_id):
        # Code to delete a vector from the database using its ID
        pass

    def close_connection(self):
        # Code to close the connection to the vector database
        pass