class RagService:

    @staticmethod
    def build_context(results):

        context = ""

        pages = []

        for item in results:

            page = item.payload["page"]

            text = item.payload["text"]

            context += f"\nPage {page}\n{text}\n"

            pages.append(page)

        pages = sorted(list(set(pages)))

        return context, pages