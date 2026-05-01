from abc import ABC, abstractmethod
from app.schemas.raw_file import RawFile
from app.schemas.product_candidate import ProductCandidate


class BaseExtractor(ABC):
    @abstractmethod
    def extract(self, raw_file: RawFile, **kwargs) -> list[ProductCandidate]:
        raise NotImplementedError
