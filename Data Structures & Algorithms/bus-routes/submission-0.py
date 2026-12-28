class Solution:
    def numBusesToDestination(self, routes: List[List[int]], source: int, target: int) -> int:
        from collections import defaultdict, deque


        if source == target:
            return 0 # if source and target is the same

        # we need to build a stops_to_routes dict, so that ca be used to retrieve all connected routes that share a stop
        stops_to_routes = defaultdict(list)
        Q = deque()
        visited_routes = set()
        used_stops = set() # we just mark the stops we already processed so it doesnt scan the stop_to_routes map again and again

        buses = 1

        # we need to map indices -> set of stops for each routes
        route_sets = [set(r) for r in routes]

        # we need to build the stop_to_routes dict
        for i, r in enumerate(routes):
            for stop in r:
                stops_to_routes[stop].append(i)

        # multi source what if there are severl source stops
        for r in stops_to_routes[source]:
            visited_routes.add(r) # these are indices right?
            Q.append(r)

        used_stops.add(source)


        while Q:
            for _ in range(len(Q)):
                r = Q.popleft() # we pop the route first
                print(r)
    # first we check if we reached the target or not
                if target in route_sets[r]:
                    return buses

                # then we iterate over the stops in this routes and get the adjacency edges
                for stop in routes[r]:
                    if stop in used_stops:
                        continue
                    used_stops.add(stop) # so that we dont visited the same stop and query the stop_to_routes over and over again.


                    for nei_route in stops_to_routes[stop]:
                        if nei_route not in visited_routes:
                            visited_routes.add(nei_route)
                            Q.append(nei_route) 

            buses += 1

        return -1