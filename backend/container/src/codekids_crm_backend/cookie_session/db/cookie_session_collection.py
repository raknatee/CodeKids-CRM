from datetime import datetime, timezone

from pymongo.collection import Collection

from codekids_crm_backend.cookie_session.db.cookie_session_schema import CookieSessionSchema
from codekids_crm_backend.core.db import get_database

MAX_AGE_DOCUMENT: int = 60*60*24*7

class CookieSessionCollection:
    
    @staticmethod
    def get_collection()->Collection[CookieSessionSchema]:
        return get_database()['cookie_session']
    
    @staticmethod
    def init_index()->None:
        col = CookieSessionCollection.get_collection()
        col.create_index("created_time", expireAfterSeconds=MAX_AGE_DOCUMENT)
        col.create_index("hashed_session_id", unique=True)
        
    
    @staticmethod
    def add_cookie_session_doc(session: CookieSessionSchema)->bool:
        CookieSessionCollection.get_collection().insert_one(session)
        return True
    
    @staticmethod
    def get_user_id(hashed_session: str)->str|None:
        doc = CookieSessionCollection.get_collection().find_one({"hashed_session_id": hashed_session})
        if doc is None:
            return None
        CookieSessionCollection.reset_created_time(hashed_session)
        return doc['user_id']
    
    @staticmethod
    def reset_created_time(hashed_session: str)->None:
        doc = CookieSessionCollection.get_collection().find_one_and_update(
            {"hashed_session_id": hashed_session},
            {"$set": {
                "created_time": datetime.now(timezone.utc)
            }}
        )