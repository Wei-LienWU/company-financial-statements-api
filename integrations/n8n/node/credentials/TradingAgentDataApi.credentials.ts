import type {
	IAuthenticateGeneric,
	Icon,
	ICredentialTestRequest,
	ICredentialType,
	INodeProperties,
} from 'n8n-workflow';

export class TradingAgentDataApi implements ICredentialType {
	name = 'tradingAgentDataApi';

	displayName = 'Trading Agent Data API';

	icon: Icon = {
		light: 'file:../nodes/TradingAgentData/tradingAgentData.svg',
		dark: 'file:../nodes/TradingAgentData/tradingAgentData.dark.svg',
	};

	documentationUrl = 'https://www.tradingagentapp.com/developers';

	properties: INodeProperties[] = [
		{
			displayName: 'API Key',
			name: 'apiKey',
			type: 'string',
			typeOptions: { password: true },
			required: true,
			default: 'demo',
			description:
				'The key demo reads the sample companies. Your own key is at https://www.tradingagentapp.com/account/api-keys.',
		},
	];

	authenticate: IAuthenticateGeneric = {
		type: 'generic',
		properties: { headers: { Authorization: '=Bearer {{$credentials.apiKey}}' } },
	};

	test: ICredentialTestRequest = {
		request: {
			baseURL: 'https://www.tradingagentapp.com',
			url: '/api/v1/fundamentals',
			qs: { ticker: '0403091220.BE', view: 'latest', metric: 'equity' },
		},
	};
}
