import {
	NodeConnectionTypes,
	type IDataObject,
	type IExecuteSingleFunctions,
	type IN8nHttpFullResponse,
	type INodeExecutionData,
	type INodeType,
	type INodeTypeDescription,
} from 'n8n-workflow';

/** One item for each figure, with the source notice that must stay with it. */
async function rowsWithSource(
	this: IExecuteSingleFunctions,
	_items: INodeExecutionData[],
	response: IN8nHttpFullResponse,
): Promise<INodeExecutionData[]> {
	const body = response.body as IDataObject;
	const notices = (body.attribution ?? {}) as IDataObject;
	const company = (body.company ?? {}) as IDataObject;
	return ((body.data ?? []) as IDataObject[]).map((row) => ({
		json: {
			company: company.name,
			id: body.ticker,
			line: row.m,
			value: row.v,
			unit: row.u,
			year: row.fy,
			period: row.fp,
			period_end: row.end,
			filed: row.filed,
			form: row.form,
			basis: row.basis,
			source: notices[row.mkt as string],
		},
	}));
}

export class TradingAgentData implements INodeType {
	description: INodeTypeDescription = {
		displayName: 'Trading Agent Data',
		name: 'tradingAgentData',
		icon: { light: 'file:tradingAgentData.svg', dark: 'file:tradingAgentData.dark.svg' },
		group: ['input'],
		version: 1,
		subtitle: '={{ $parameter["operation"] }}',
		description: 'Read company accounts filed with official registers, private companies included',
		defaults: { name: 'Trading Agent Data' },
		usableAsTool: true,
		inputs: [NodeConnectionTypes.Main],
		outputs: [NodeConnectionTypes.Main],
		credentials: [{ name: 'tradingAgentDataApi', required: true }],
		requestDefaults: {
			baseURL: 'https://www.tradingagentapp.com',
			headers: { Accept: 'application/json' },
		},
		properties: [
			{
				displayName: 'Resource',
				name: 'resource',
				type: 'options',
				noDataExpression: true,
				options: [{ name: 'Company', value: 'company' }],
				default: 'company',
			},
			{
				displayName: 'Operation',
				name: 'operation',
				type: 'options',
				noDataExpression: true,
				displayOptions: { show: { resource: ['company'] } },
				options: [
					{
						name: 'Find',
						value: 'find',
						action: 'Find a company',
						description: 'Find a company ID from a name, a symbol or a registration number',
						routing: {
							request: { method: 'GET', url: '/api/search' },
							output: { postReceive: [{ type: 'rootProperty', properties: { property: 'results' } }] },
						},
					},
					{
						name: 'Get History',
						value: 'getHistory',
						action: 'Get several years of accounts',
						description: 'Several years of chosen lines, one item for each figure',
						routing: {
							request: { method: 'GET', url: '/api/v1/fundamentals', qs: { view: 'history' } },
							output: { postReceive: [rowsWithSource] },
						},
					},
					{
						name: 'Get Latest Accounts',
						value: 'getLatest',
						action: 'Get the latest accounts of a company',
						description: 'The latest filed value of every line, with period end and filing date',
						routing: {
							request: { method: 'GET', url: '/api/v1/fundamentals', qs: { view: 'latest' } },
						},
					},
				],
				default: 'getLatest',
			},
			{
				displayName: 'Name or Number',
				name: 'query',
				type: 'string',
				required: true,
				default: '',
				placeholder: 'e.g. Solvay',
				description: 'Company name, stock symbol or registration number',
				displayOptions: { show: { resource: ['company'], operation: ['find'] } },
				routing: { send: { type: 'query', property: 'q' } },
			},
			{
				displayName: 'Company ID',
				name: 'companyId',
				type: 'string',
				required: true,
				default: '',
				placeholder: 'e.g. 0403091220.BE',
				description: "The registration number with the country's ending, or a US stock symbol",
				displayOptions: { show: { resource: ['company'], operation: ['getLatest', 'getHistory'] } },
				routing: { send: { type: 'query', property: 'ticker' } },
			},
			{
				displayName: 'Additional Fields',
				name: 'additionalFields',
				type: 'collection',
				placeholder: 'Add Field',
				default: {},
				displayOptions: { show: { resource: ['company'], operation: ['getLatest', 'getHistory'] } },
				options: [
					{
						displayName: 'Lines',
						name: 'lines',
						type: 'string',
						default: '',
						placeholder: 'e.g. revenue,net_income,equity',
						description: 'The lines to return, separated by commas. Empty returns all of them.',
						routing: { send: { type: 'query', property: 'metric', value: '={{ $value || undefined }}' } },
					},
					{
						displayName: 'On File By',
						name: 'asOf',
						type: 'string',
						default: '',
						placeholder: 'e.g. 2024-12-31',
						description: 'Only figures filed on or before this day (YYYY-MM-DD)',
						routing: { send: { type: 'query', property: 'as_of', value: '={{ $value || undefined }}' } },
					},
				],
			},
			{
				displayName: 'Additional Fields',
				name: 'additionalFields',
				type: 'collection',
				placeholder: 'Add Field',
				default: {},
				displayOptions: { show: { resource: ['company'], operation: ['find'] } },
				options: [
					{
						displayName: 'Country Code',
						name: 'market',
						type: 'string',
						default: '',
						placeholder: 'e.g. BE',
						description: 'Keep one country, for example BE, DK, JP or US',
						routing: { send: { type: 'query', property: 'market', value: '={{ $value || undefined }}' } },
					},
				],
			},
		],
	};
}
