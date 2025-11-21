#!/usr/bin/env python
"""Test script to verify the fix for :meta public: on variables."""

import sys
import os
import tempfile
import shutil
from pathlib import Path

# Add the sphinx directory to the path
sys.path.insert(0, '/Users/calio/swebench_gva/sphinx-doc__sphinx-8593')

def test_meta_public_on_variables():
    """Test that :meta public: works on variables."""
    
    # Create a temporary directory for the test
    tmpdir = tempfile.mkdtemp()
    try:
        # Create a test module with variables marked with :meta public:
        test_module_path = Path(tmpdir) / 'test_module.py'
        test_module_path.write_text('''
"""Test module."""

_public_var = None  #: :meta public:
_private_var = None  #: :meta private:
public_var = None
''')
        
        # Create a Sphinx project
        source_dir = Path(tmpdir) / 'source'
        build_dir = Path(tmpdir) / 'build'
        source_dir.mkdir()
        build_dir.mkdir()
        
        # Create conf.py
        conf_py = source_dir / 'conf.py'
        conf_py.write_text(f'''
import sys
sys.path.insert(0, {repr(tmpdir)})

project = 'Test'
extensions = ['sphinx.ext.autodoc']
''')
        
        # Create index.rst
        index_rst = source_dir / 'index.rst'
        index_rst.write_text('''
Test
====

.. automodule:: test_module
   :members:
''')
        
        # Build the documentation
        from sphinx.cmd.build import main as sphinx_main
        
        result = sphinx_main([
            '-b', 'html',
            '-W',  # Treat warnings as errors
            str(source_dir),
            str(build_dir)
        ])
        
        if result != 0:
            print(f"Build failed with code {result}")
            return False
        
        # Check the generated HTML
        index_html = build_dir / 'index.html'
        if not index_html.exists():
            print("index.html not found")
            return False
        
        html_content = index_html.read_text()
        
        # Check if _public_var is in the output
        if '_public_var' in html_content:
            print("✓ _public_var is shown in the output (PASS)")
        else:
            print("✗ _public_var is NOT shown in the output (FAIL)")
            return False
        
        # Check if _private_var is NOT in the output (unless private-members is set)
        if '_private_var' not in html_content:
            print("✓ _private_var is NOT shown in the output (PASS)")
        else:
            print("✗ _private_var is shown in the output (FAIL)")
            return False
        
        return True
        
    finally:
        # Clean up
        shutil.rmtree(tmpdir)

if __name__ == '__main__':
    success = test_meta_public_on_variables()
    sys.exit(0 if success else 1)
