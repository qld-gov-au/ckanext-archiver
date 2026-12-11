from ckan.plugins.toolkit import config

# directory to save downloaded files to
ARCHIVE_DIR = config.get('ckanext-archiver.archive_dir', '/tmp/archive')

# Max content-length of archived files, larger files will be ignored
MAX_CONTENT_LENGTH = int(config.get('ckanext-archiver.max_content_length',
                                    50000000))


def get_user_agent_string():
    user_agent_string = config.get('ckanext-archiver.user_agent_string', None)
    return user_agent_string if user_agent_string else ' '.join(item for item in [
        config.get('ckan.site_title'), config.get('ckan.site_url'), 'ckanext-archiver'
    ] if item)
