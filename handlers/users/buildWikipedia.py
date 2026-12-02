import asyncio
import wikipedia


async def buildWikipedia(text: str) -> dict:
    wikipedia.set_lang('uz')

    try:
        page = wikipedia.page(text)

        return {
            'title': page.title,
            'content': page.content[:500],
            'url': page.url,
        }

    except wikipedia.exceptions.DisambiguationError as e:
        return {
            'error': 'Bir nechta mos sahifa topildi',
            'options': e.options[:5],
        }

    except wikipedia.exceptions.PageError as e:
        return {
            'error': f'Sahifa topilmadi: {str(e)}'
        }

    except wikipedia.exceptions.HTTPTimeoutError:
        return {
            'error': 'Wikipedia serveri javob bermadi'
        }

    except Exception as e:
        return {
            'error': str(e)
        }


if __name__ == '__main__':
    print(asyncio.run(buildWikipedia('Toshkent')))