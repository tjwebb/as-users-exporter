import argparse
import csv
from google.cloud import discoveryengine_v1 as discoveryengine
from google.genai import types


def export_discoveryengine_licenses(project_id, location):
    output_file = f'as_licenses_{project_id}_{location}.csv'
    try:
        client = discoveryengine.UserLicenseServiceClient()
        parent = f'projects/{project_id}/locations/{location}/userStores/*'

        request = discoveryengine.ListUserLicensesRequest(parent=parent)

        print('Getting AS licenses...')
        page_result = client.list_user_licenses(request=request)
        
        license_list = []
        for user_license in page_result:
            license_data = {
                'name': user_license.name,
                'state': discoveryengine.UserLicense.State(user_license.state).name,
                'email_address': user_license.email_address,
                'create_time': user_license.create_time,
                'update_time': user_license.update_time,
            }
            license_list.append(license_data)

        with open(output_file, 'w', newline='') as f:
            if not license_list:
                print('No user licenses found.')
                return

            fieldnames = license_list[0].keys()
            writer = csv.DictWriter(f, fieldnames=fieldnames)
            writer.writeheader()
            writer.writerows(license_list)
            
        print(f'Exported {len(license_list)} user licenses to {output_file}')
        
    except Exception as e:
        print(f'Something happened: {e}')

if __name__ == '__main__':
    parser = argparse.ArgumentParser(prog='as-users-exporter')
    parser.add_argument('--project_id', type=str, required=True)
    parser.add_argument('--location', type=str, default='global')

    args = parser.parse_args()

    export_discoveryengine_licenses(args.project_id, args.location)


