from io import StringIO
import json

from tuneio.product_config import ProductConfig
from tuneio.terminal import Workspace


def test_cleanup_previews_and_preserves_application_files(tmp_path):
    config_path = tmp_path / 'autotuner.json'
    config_path.write_text(ProductConfig(upstream='http://127.0.0.1:3000').model_dump_json())
    report = tmp_path / 'report.json'
    report.write_text(json.dumps(dict(schema_version=1, kind='passive', baseline_id='id',
                                      tool_version='test', config_digest='digest')))
    app = tmp_path / 'app.json'
    app.write_text('{}')
    output = StringIO()
    workspace = Workspace(tmp_path, config_path, None, StringIO('2\n1\n'), output, plain=True)
    workspace.clear_project_data()
    assert config_path.exists() and report.exists()
    workspace.clear_project_data()
    assert not config_path.exists() and not report.exists()
    assert app.exists()
    assert 'Removed 2 of 2' in output.getvalue()

