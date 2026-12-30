class UF:
    def __init__(self, n):
        self.parent = [ i for i in range(n)] # the nodes are parents of their wn
        self.size = [1] * n # the sizes for rank

    def find(self, u):
        if self.parent[u] != u:
            self.parent[u] = self.find(self.parent[u])
            
        return self.parent[u]	


    def union(self, u,v):
        pu, pv = self.find(u), self.find(v)

        if pu == pv:
            return False # nothing to union, they are already unioned

        if self.size[pu] >= self.size[pv]:
            # u absorbs v tree
            self.parent[pv] = pu
            self.size[pu] += self.size[pv]
        else:
            self.parent[pu] = pv
            self.size[pv] += self.size[pu]

        return True

class Solution:
    def accountsMerge(self, accounts: List[List[str]]) -> List[List[str]]:


        # now we do the account merging steps
        # we need a data structure a map between Emails -> which account id it belongs to
        M = { } # email -> first acc id it belongs to

        uf = UF(len(accounts))

        # next the union pass

        # we go through each account i and their emails, if email not in M, we make an entry, if they are in M, we just do union

        for i, account in enumerate(accounts):
            for email in account[1:]:
                # take all the emails
                if email not in M:
                    M[email] = i # the acc id and created only once
                else:
                    # we found an email in the map, we union
                    uf.union(M[email], i) # we do uf with the acc id i and M[email] here

        # after all the union is done, we need to group things. we need to collect the emails of each group. We have two structres, the unioned sets and also the email -> id map. we can just loop over the email->id M and for each email, we just find the root of the group with find and setup a root->(set of emails) and add to the set, next is the final ans formation

        groups = defaultdict(set) # root id -> set of emails that belong to them, its a general grouping

        for email in M:
            root = uf.find(M[email])
            if root not in groups:
                groups[root] # we make an empty set
            # then we add the emails
            groups[root].add(email) # this adds the emaail to the proper group where the key is the uf root

        res = [ ]
        # then after collection we go over the groups,
        for root, emails in groups.items():
            temp = [ ]
            name = accounts[root][0]
            temp.append(name)
            emails = sorted(list(emails))
            temp.extend(emails)
            res.append(temp)

        return res

        