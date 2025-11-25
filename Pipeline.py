import os
import subprocess
import time
import XmlModule



class RunPipeline:

    demo_path = os.path.abspath(os.path.join(os.path.dirname(__file__),  "PipelineResult", "demo.tgw"))
    report_xml_path = os.path.abspath(os.path.join(os.path.dirname(__file__), "PipelineResult", "demo.reports.xml"))



    @staticmethod
    def delete_file_if_exists(path):
        """Delete the file if it exists."""
        if os.path.exists(path):
            os.remove(path)

    @staticmethod
    def is_process_running(process_name):
        """Check if a process is running by name."""
        try:
            # Use subprocess to get a list of current processes
            output = subprocess.check_output(['tasklist']).decode('utf-8')
            check=process_name in output
            return check
        except Exception as e:
            print(f"Error checking process: {e}")
            return False

    @classmethod
    def run_pipeline_com(cls, filepathd):
        """Run the pipeline communication process."""
        try:
            cls.delete_file_if_exists(cls.demo_path)
            cls.delete_file_if_exists(cls.report_xml_path)

            # Prepare the command to run Pipeline Studio
            # process = subprocess.run([r'C:\Program Files (x86)\Emerson\PipelineStudio 4.2.1\PLStudio\PLStudio.exe',"/Import"])


            command = [
                r'C:\Program Files (x86)\Emerson\PipelineStudio 4.2.1\PLStudio\PlStudio.exe',
                '/ImportXMLFile',
                filepathd,
                '/SaveConfig',
                cls.demo_path,
                '/CloseWhenFinished'
            ]

            # Execute the command
            # process = subprocess.Popen(command, cwd=r'C:\Program Files (x86)\Emerson\PipelineStudio 4.2.1\PLStudio')
            process = subprocess.run(command)
            # process.wait()

            # Check that the demo file was created
            if os.path.exists(cls.demo_path):
                # Prepare the command to run transient
                command_transient = [
                    r'C:\Program Files (x86)\Emerson\PipelineStudio 4.2.1\PLStudio\PlStudio.exe',
                    # '/RunTransient',
                    '/RunSteady',
                    '/CloseWhenFinished',
                    cls.demo_path
                ]

                # Run the transient process
                transient_process = subprocess.run(command_transient)
                # Polling for process completion
                while  cls.is_process_running("PLSDataToXML"):
                    time.sleep(5)

                # transient_process.wait()  # Wait for the transient process to finish
                return True

            return False

        except Exception as e:
            print(f"Error: {e}")
            return False


# Example usage
if __name__ == "__main__":
    filepathd = os.path.abspath(os.path.join(os.path.dirname(__file__), "GasNetwork.xml"))
    # result = RunPipeline.run_pipeline_com(filepathd)
    # xml_obj=XmlModule.xml(filepathd).create_xml()
    # print(f"Pipeline run successful: {result}")