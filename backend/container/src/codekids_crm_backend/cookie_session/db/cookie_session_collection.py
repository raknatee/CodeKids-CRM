from pymongo.collection import Collection

from codekids_crm_backend.cookie_session.db.cookie_session_schema import CookieSessionSchema
from codekids_crm_backend.core.db import get_database

class CookieSessionCollection:
    
    @staticmethod
    def get_collection()->Collection[CookieSessionSchema]:
        return get_database()['cookie_session']
    
    @staticmethod
    def add_cookie_session_doc(session: CookieSessionSchema)->bool:
        CookieSessionCollection.get_collection().insert_one(session)
        return True
    
    @staticmethod
    def get_user_id(hashed_session: str)->str|None:
        doc = CookieSessionCollection.get_collection().find_one({"hashed_session_id": hashed_session})
        if doc is None:
            return None
        return doc['user_id']